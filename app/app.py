from fastapi import FastAPI , HTTPException
from app.schemas import PostCreate
app = FastAPI()

text_posts = {
    0: {"title": "Blue Economy", "content": "Sustainable marine resources are the future of coastal innovation."},
    1: {"title": "Flask Tip", "content": "Use environment variables for your SECRET_KEY to keep your app secure."},
    2: {"title": "Computer Vision", "content": "OpenCV makes real-time image processing accessible for AI projects."},
    3: {"title": "Startup Life", "content": "Turning waste into value is the ultimate circular economy win."},
    4: {"title": "Python Trick", "content": "Use 'zip()' to iterate over two lists in parallel efficiently."},
    5: {"title": "UX Design", "content": "A simple UI often beats a complex one for user retention."},
    6: {"title": "Eco-Tech", "content": "AI can help monitor marine biodiversity more accurately than humans."},
    7: {"title": "API Design", "content": "Keep your endpoints RESTful and your documentation clear."},
    8: {"title": "Market Research", "content": "Always validate your problem before building the full solution."},
    9: {"title": "Performance", "content": "NumPy arrays are significantly faster than Python lists for math operations."}
}
@app.get("/posts")
def posts(limit : int = 5):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_post(id: int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found azbi!")
    return {id: text_posts.get(id)}

@app.post("/posts")
def create_post(post : PostCreate) -> PostCreate:
    new_post = {"title": post.title, "content": post.content}
    text_posts[max(text_posts.keys())+1 ] = new_post
    return new_post

@app.delete("/posts/{id}")
def delete_post(id : int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found!")
    deleted_post = text_posts.pop(id)
    return {"message": "Post deleted successfully", "post": deleted_post} 