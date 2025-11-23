import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

async def test_connection():
    try:
        client = AsyncIOMotorClient(os.getenv("MONGODB_URL"))
        # Test ping
        await client.admin.command('ping')
        print("✅ MongoDB connection SUCCESS!")
        
        # List databases
        dbs = await client.list_database_names()
        print(f"📚 Databases: {dbs}")
        
        client.close()
    except Exception as e:
        print(f"❌ MongoDB connection FAILED: {e}")

asyncio.run(test_connection())