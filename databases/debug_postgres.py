import asyncio
from dotenv import load_dotenv
import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy import text

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

async def debug_connection():
    engine = create_async_engine(DATABASE_URL, echo=True)  # echo=True to see SQL
    
    try:
        # Test 1: Simple query
        print("Test 1: Simple SELECT")
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT 1 as test"))
            print(f"Result: {result.fetchone()}")
        
        print("\n---\n")
        
        # Test 2: List existing tables
        print("Test 2: List existing tables")
        async with engine.begin() as conn:
            result = await conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
            """))
            tables = result.fetchall()
            print(f"Existing tables: {tables}")
        
        print("\n---\n")
        
        # Test 3: Create table with explicit SQL
        print("Test 3: Create simple table")
        async with engine.begin() as conn:
            await conn.execute(text("DROP TABLE IF EXISTS debug_test"))
            await conn.execute(text("""
                CREATE TABLE debug_test (
                    id INT PRIMARY KEY,
                    name TEXT
                )
            """))
            print("Table created")
            
            # Verify it exists
            result = await conn.execute(text("SELECT * FROM debug_test"))
            print(f"Query succeeded: {result.fetchall()}")
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        await engine.dispose()

asyncio.run(debug_connection())