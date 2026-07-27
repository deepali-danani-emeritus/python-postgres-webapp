import asyncio
import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine

# Load .env file
load_dotenv()

# Get database URL from .env
DATABASE_URL = os.getenv("DATABASE_URL")

async def test_db():
    print(f"Testing connection to: {DATABASE_URL}")
    
    try:
        engine = create_async_engine(DATABASE_URL, echo=False)
        async with engine.begin() as conn:
            result = await conn.execute(__import__('sqlalchemy').text("SELECT 1"))
            print("✅ Database connection successful!")
            print(f"Result: {result.fetchone()}")
    except Exception as e:
        print(f"❌ Connection failed: {e}")

# Run the test
asyncio.run(test_db())