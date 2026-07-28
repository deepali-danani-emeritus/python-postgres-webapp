import asyncio
from dotenv import load_dotenv
import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy import text

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

async def transaction_example():
    engine = create_async_engine(DATABASE_URL, echo=False)
    
    print("Example 1: AUTO-ROLLBACK on error")
    print("="*50)
    
    try:
        async with engine.begin() as conn:
            print("1. Creating table...")
            await conn.execute(text("""
                CREATE TABLE IF NOT EXISTS accounts (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255),
                    balance DECIMAL(10, 2)
                )
            """))
            
            print("2. Inserting Alice with $1000...")
            await conn.execute(text("""
                INSERT INTO accounts (name, balance) VALUES ('Alice', 1000)
                ON CONFLICT DO NOTHING
            """))
            
            print("3. Inserting Bob with $500...")
            await conn.execute(text("""
                INSERT INTO accounts (name, balance) VALUES ('Bob', 500)
                ON CONFLICT DO NOTHING
            """))
            
            print("4. Intentional ERROR - trying to insert invalid data...")
            await conn.execute(text("""
                INSERT INTO accounts (name, balance) 
                VALUES ('Charlie', 'INVALID')  -- This will fail!
            """))
            
            print("5. This should NOT print...")
    
    except Exception as e:
        print(f"❌ Error caught: {e}")
        print("✅ Transaction auto-rolled back!\n")
    
    # Verify data
    print("Checking final data:")
    async with engine.begin() as conn:
        result = await conn.execute(text("SELECT COUNT(*) FROM accounts"))
        count = result.fetchone()[0]
        print(f"Total accounts: {count}")
        print("(Should be 0 because transaction rolled back)\n")
    
    print("\n" + "="*50)
    print("Example 2: MANUAL ROLLBACK with AsyncSession")
    print("="*50)
    
    from sqlalchemy.ext.asyncio import AsyncSession
    
    session = AsyncSession(engine)
    
    try:
        print("1. Starting transaction...")
        
        # Insert Alice
        print("2. Inserting Alice...")
        await session.execute(text("""
            INSERT INTO accounts (name, balance) VALUES ('Alice', 1000)
            ON CONFLICT DO NOTHING
        """))
        
        # Insert Bob
        print("3. Inserting Bob...")
        await session.execute(text("""
            INSERT INTO accounts (name, balance) VALUES ('Bob', 500)
            ON CONFLICT DO NOTHING
        """))
        
        print("4. Simulating error condition...")
        # Simulate an error in application logic
        if True:  # Your error condition
            raise ValueError("Business logic error: accounts must have positive balance")
        
        print("5. This should NOT print...")
        await session.commit()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("✅ Rolling back transaction...")
        await session.rollback()
    
    finally:
        await session.close()
    
    print("\nChecking final data after manual rollback:")
    async with engine.begin() as conn:
        result = await conn.execute(text("SELECT COUNT(*) FROM accounts"))
        count = result.fetchone()[0]
        print(f"Total accounts: {count}")
        print("(Should be 0 because we rolled back)\n")
    
    print("\n" + "="*50)
    print("Example 3: SUCCESSFUL transaction")
    print("="*50)
    
    session = AsyncSession(engine)
    
    try:
        print("1. Starting transaction...")
        
        # Delete old data
        await session.execute(text("DELETE FROM accounts"))
        
        print("2. Inserting valid accounts...")
        await session.execute(text("""
            INSERT INTO accounts (name, balance) VALUES ('Alice', 1000)
        """))
        await session.execute(text("""
            INSERT INTO accounts (name, balance) VALUES ('Bob', 500)
        """))
        
        print("3. Transfer $100 from Alice to Bob...")
        await session.execute(text("""
            UPDATE accounts SET balance = balance - 100 WHERE name = 'Alice'
        """))
        await session.execute(text("""
            UPDATE accounts SET balance = balance + 100 WHERE name = 'Bob'
        """))
        
        print("4. Committing transaction...")
        await session.commit()
        print("✅ Transaction committed successfully!\n")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        await session.rollback()
    
    finally:
        await session.close()
    
    print("Final balances:")
    async with engine.begin() as conn:
        result = await conn.execute(text("""
            SELECT name, balance FROM accounts ORDER BY name
        """))
        for row in result.fetchall():
            print(f"  {row[0]}: ${row[1]}")
    
    await engine.dispose()

asyncio.run(transaction_example())