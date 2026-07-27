import asyncio
from dotenv import load_dotenv
import os
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

async def sql_operations():
    engine = create_async_engine(DATABASE_URL, echo=False)
    
    try:
        # CREATE TABLE
        print("1. CREATE TABLE")
        async with engine.begin() as conn:
            await conn.execute(text("""
                CREATE TABLE IF NOT EXISTS employees (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    email VARCHAR(255) UNIQUE,
                    age INT,
                    salary DECIMAL(10, 2)
                )
            """))
            print("✅ Table created\n")
        
        # INSERT - Add new records
        print("2. INSERT - Add new employees")
        async with engine.begin() as conn:
            await conn.execute(text("""
                INSERT INTO employees (name, email, age, salary)
                VALUES ('Alice', 'alice@company.com', 30, 50000)
                ON CONFLICT (email) DO NOTHING
            """))
            await conn.execute(text("""
                INSERT INTO employees (name, email, age, salary)
                VALUES ('Bob', 'bob@company.com', 25, 45000)
                ON CONFLICT (email) DO NOTHING
            """))
            print("✅ 2 employees inserted\n")
        
        # SELECT - Query data
        print("3. SELECT - Get all employees")
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT * FROM employees"))
            rows = result.fetchall()
            for row in rows:
                print(f"  - {row}")
        print()
        
        # UPDATE - Modify existing records
        print("4. UPDATE - Increase Alice's salary")
        async with engine.begin() as conn:
            await conn.execute(text("""
                UPDATE employees 
                SET salary = 55000 
                WHERE name = 'Alice'
            """))
            print("✅ Alice's salary updated\n")
        
        # SELECT - Verify update
        print("5. SELECT - Verify update")
        async with engine.begin() as conn:
            result = await conn.execute(text("""
                SELECT name, salary FROM employees WHERE name = 'Alice'
            """))
            row = result.fetchone()
            print(f"  Alice's new salary: ${row[1]}\n")
        
        # DELETE - Remove records
        print("6. DELETE - Remove Bob")
        async with engine.begin() as conn:
            await conn.execute(text("""
                DELETE FROM employees WHERE name = 'Bob'
            """))
            print("✅ Bob deleted\n")
        
        # SELECT - Final count
        print("7. SELECT - Final employee count")
        async with engine.begin() as conn:
            result = await conn.execute(text("""
                SELECT COUNT(*) FROM employees
            """))
            count = result.fetchone()[0]
            print(f"  Total employees: {count}\n")
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    finally:
        await engine.dispose()

asyncio.run(sql_operations())