import httpx
import asyncio

async def test_register():
    async with httpx.AsyncClient() as client:
        # Test 1: Register a new user
        response = await client.post(
            "http://localhost:8000/auth/register",
            json={
                "email": "test2@example.com",
                "password": "testpassword123"
            }
        )
        print(f"Test 1 - New user registration:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}\n")
        
        # Test 2: Try registering the same user again
        response = await client.post(
            "http://localhost:8000/auth/register",
            json={
                "email": "test2@example.com",
                "password": "testpassword123"
            }
        )
        print(f"Test 2 - Duplicate email:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}\n")
        
        # Test 3: Try with invalid email
        response = await client.post(
            "http://localhost:8000/auth/register",
            json={
                "email": "notanemail",
                "password": "testpassword123"
            }
        )
        print(f"Test 3 - Invalid email:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")

asyncio.run(test_register())
