import httpx
import asyncio

async def test_upload():
    async with httpx.AsyncClient() as client:
        # First, register a user
        print("1. Registering user...")
        reg_response = await client.post(
            "http://localhost:8000/auth/register",
            json={
                "email": "testuser@example.com",
                "password": "testpassword123"
            }
        )
        print(f"   Registration status: {reg_response.status_code}")
        
        # Login to get token
        print("\n2. Logging in...")
        login_response = await client.post(
            "http://localhost:8000/auth/jwt/login",
            data={
                "username": "testuser@example.com",
                "password": "testpassword123"
            }
        )
        print(f"   Login status: {login_response.status_code}")
        token = login_response.json()["access_token"]
        print(f"   Got token: {token[:20]}...")
        
        # Try upload (without actual file)
        print("\n3. Testing upload endpoint...")
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create a simple test file
        with open("test_image.txt", "wb") as f:
            f.write(b"test image content")
        
        with open("test_image.txt", "rb") as f:
            files = {"file": ("test_image.txt", f, "text/plain")}
            data = {"caption": "Test post"}
            upload_response = await client.post(
                "http://localhost:8000/upload",
                headers=headers,
                files=files,
                data=data
            )
        
        print(f"   Upload status: {upload_response.status_code}")
        print(f"   Response: {upload_response.text[:200]}")

asyncio.run(test_upload())
