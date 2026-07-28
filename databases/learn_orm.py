import asyncio
from dotenv import load_dotenv
import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

from models import Employee, Base, create_tables

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

async def orm_example():
    # Create engine
    engine = create_async_engine(DATABASE_URL, echo=False)
    
    # Create tables
    print("Creating tables...")
    await create_tables(engine)
    print("✅ Tables created\n")
    
    # Create session maker
    AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    # INSERT using ORM
    print("1. INSERT - Add employees")
    async with AsyncSessionLocal() as session:
        alice = Employee(name="Alice", email="alice@orm.com", age=30, salary=50000)
        bob = Employee(name="Bob", email="bob@orm.com", age=25, salary=45000)
        
        session.add(alice)
        session.add(bob)
        await session.commit()
        
        print(f"  ✅ Added Alice: {alice}")
        print(f"  ✅ Added Bob: {bob}\n")
    
    # SELECT using ORM
    print("2. SELECT - Get all employees")
    async with AsyncSessionLocal() as session:
        stmt = select(Employee)
        result = await session.execute(stmt)
        employees = result.scalars().all()
        
        for emp in employees:
            print(f"  - {emp.name}: ${emp.salary}")
    print()
    
    # SELECT with filter
    print("3. SELECT with WHERE - Find Alice")
    async with AsyncSessionLocal() as session:
        stmt = select(Employee).where(Employee.name == "Alice")
        result = await session.execute(stmt)
        alice = result.scalar_one_or_none()
        
        if alice:
            print(f"  Found: {alice.name}, Age: {alice.age}, Salary: ${alice.salary}\n")
    
    # UPDATE using ORM
    print("4. UPDATE - Increase Alice's salary")
    async with AsyncSessionLocal() as session:
        stmt = select(Employee).where(Employee.name == "Alice")
        result = await session.execute(stmt)
        alice = result.scalar_one()
        
        alice.salary = 55000  # Just change the attribute
        await session.commit()
        
        print(f"  ✅ Alice's new salary: ${alice.salary}\n")
    
    # DELETE using ORM
    print("5. DELETE - Remove Bob")
    async with AsyncSessionLocal() as session:
        stmt = select(Employee).where(Employee.name == "Bob")
        result = await session.execute(stmt)
        bob = result.scalar_one()
        
        await session.delete(bob)
        await session.commit()
        
        print(f"  ✅ Bob deleted\n")
    
    # Final count
    print("6. COUNT - Total employees")
    async with AsyncSessionLocal() as session:
        stmt = select(Employee)
        result = await session.execute(stmt)
        count = len(result.scalars().all())
        
        print(f"  Total: {count} employees\n")
    
    await engine.dispose()

asyncio.run(orm_example())