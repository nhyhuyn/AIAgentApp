from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

class Database:
    client: AsyncIOMotorClient = None

db = Database()

async def connect_to_mongo():
    db.client = AsyncIOMotorClient(settings.mongodb_url)
    print("✅ Connected to MongoDB Atlas")

async def close_mongo_connection():
    db.client.close()
    print("❌ Disconnected from MongoDB Atlas")

def get_database():
    return db.client[settings.database_name]

def get_users_collection():
    return get_database()["users"]

def get_tokens_collection():
    return get_database()["refresh_tokens"]