from fastapi import FastAPI , HTTPException ,File , UploadFile , Form , Depends
from app.schemas import PostCreate , UserRead , UserCreate , UserUpdate
from app.db import Post , get_async_session , create_db_and_tables , User
from sqlalchemy.ext.asyncio import AsyncSession   
from contextlib import asynccontextmanager
from sqlalchemy import select
from app.images import imagekit
import shutil
import os
import uuid
import tempfile
from app.users import auth_backend , current_active_user, fastapi_users


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(fastapi_users.get_auth_router(auth_backend), prefix="/auth/jwt", tags=["auth"]) #add auth endpounts that automatically ADDED fastapi 
app.include_router(fastapi_users.get_register_router(UserRead , UserCreate), prefix="/auth", tags=["auth"]) #add register endpoint
app.include_router(fastapi_users.get_reset_password_router(), prefix="/auth", tags=["auth"]) #add reset password endpoint
app.include_router(fastapi_users.get_verify_router(UserRead), prefix="/auth", tags=["auth"]) #add email verification endpoint
app.include_router(fastapi_users.get_users_router(UserRead , UserUpdate), prefix="/users", tags=["users"]) #add user management endpoints


@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    caption: str = Form(...),
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_active_user) #darori tkon loged in
):
    temp_file_path = None

    #upload img to image kit and get the url
    try:
        with tempfile.NamedTemporaryFile(delete=False , suffix=os.path.splitext(file.filename)[1]) as temp_file: #create a temp file with same extension as the uploaded file , so we can upload it to imagekit
            temp_file_path = temp_file.name
            shutil.copyfileobj(file.file , temp_file) #copy the uploaded file to the temp file

        with open(temp_file_path, 'rb') as f:
            upload_result = imagekit.files.upload(    #upload to imagekit
                file=f, #read the temp file in binary mode
                file_name=file.filename,
                tags=["backend-upload"]
            )
        
        if upload_result.file_id: #success then create a post in the db
            
            post = Post(
                user_id=str(user.id),
                caption=caption,
                url=upload_result.url,
                file_type="video" if file.content_type.startswith("video/") else "image",
                file_name=upload_result.name
                )
            session.add(post)
            await session.commit() 
            await session.refresh(post)
            return post
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if temp_file_path and os.path.exists(temp_file_path):
            os.remove(temp_file_path)
        file.file.close()

@app.get("/feed")
async def get_feed(
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_active_user)
): #acces the db
    result = await session.execute(select(Post).order_by(Post.created_at.desc()))  #select(Post).order_by(Post.created_at.desc())\
    posts = [row[0] for row in result.all()] #convert to list // cursor object

    result = await session.execute(select(User))
    users = [row[0] for row in result.all()]
    user_dict = {u.id: u.email for u in users}

    posts_data = []
    for post in posts:
        posts_data.append(
            {
                "id": str(post.id),
                "user_id": str(post.user_id),
                "caption": post.caption,
                "url": post.url,
                "file_type": post.file_type,
                "file_name": post.file_name,
                "created_at": post.created_at.isoformat(),
                "is_owner": post.user_id == user.id,
                "email": user_dict.get(post.user_id, "unknown user")
                
            }
        )
    return {"posts": posts_data}

@app.delete("/post/{post_id}")
async def delete_post(
    post_id: str, 
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_active_user)
):
    try:
        post_uuid = uuid.UUID(post_id) #convert the string id to uuid object
        result = await session.execute(select(Post).where(Post.id == post_uuid))
        post = result.scalars().first()
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        
        if post.user_id != str(user.id):
            raise HTTPException(status_code=403, detail="You can only delete your own posts")
        
        await session.delete(post)
        await session.commit()
        return {"success": "Post deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    