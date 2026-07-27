import asyncio
import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

# Load .env file
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

async def test_query():
    print(f"Connecting to: {DATABASE_URL}\n")
    
    engine = create_async_engine(DATABASE_URL, echo=False)
    
    try:
        # Execute a simple query
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT 1 as test"))
            row = result.fetchone()
            print(f"✅ Connection successful!")
            print(f"Query result: {row}")
            
        print("\n---\n")
        
        # Create a test table
        async with engine.begin() as conn:
            await conn.execute(text("""
                CREATE TABLE IF NOT EXISTS test_employees (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    email VARCHAR(255) UNIQUE,
                    age INT
                )
            """))
            print("✅ Table created (or already exists)")
        
        print("\n---\n")
        
        # Insert sample data
        async with engine.begin() as conn:
            await conn.execute(text("""
                INSERT INTO test_employees (name, email, age) 
                VALUES ('Alice', 'alice@test.com', 30)
                ON CONFLICT (email) DO NOTHING
            """))
            print("✅ Data inserted")
        
        print("\n---\n")
        
        # Query the data back
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT * FROM test_employees"))
            rows = result.fetchall()
            print(f"✅ Retrieved {len(rows)} row(s)")
            for row in rows:
                print(f"  - {row}")
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    finally:
        await engine.dispose()

# Run
asyncio.run(test_query())