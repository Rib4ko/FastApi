import httpx
import asyncio

async def test_complete():
    async with httpx.AsyncClient(timeout=10) as client:
        # Register user
        print("Registering user...")
        reg = await client.post(
            "http://localhost:8000/auth/register",
            json={"email": "user@test.com", "password": "password123"}
        )
        print(f"Register: {reg.status_code}")
        
        # Login
        print("\nLogging in...")
        login = await client.post(
            "http://localhost:8000/auth/jwt/login",
            data={"username": "user@test.com", "password": "password123"}
        )
        print(f"Login: {login.status_code}")
        if login.status_code != 200:
            print(f"Error: {login.text}")
            return
            
        token = login.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create a test file
        with open("test_file.txt", "wb") as f:
            f.write(b"test content")
        
        # Upload
        print("\nUploading...")
        with open("test_file.txt", "rb") as f:
            files = {"file": ("test_file.txt", f)}
            data = {"caption": "Test post"}
            upload = await client.post(
                "http://localhost:8000/upload",
                headers=headers,
                files=files,
                data=data
            )
        print(f"Upload: {upload.status_code}")
        if upload.status_code == 200:
            print(f"Success! Response: {upload.json()}")
        else:
            print(f"Error: {upload.text[:300]}")
        
        # Get feed
        print("\nGetting feed...")
        feed = await client.get(
            "http://localhost:8000/feed",
            headers=headers
        )
        print(f"Feed: {feed.status_code}")
        if feed.status_code == 200:
            print(f"Posts: {feed.json()}")

asyncio.run(test_complete())
