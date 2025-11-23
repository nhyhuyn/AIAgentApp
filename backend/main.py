from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.database import connect_to_mongo, close_mongo_connection
from app.routes.auth import router as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    yield
    await close_mongo_connection()

app = FastAPI(title="Auth API", description="Authentication API with FastAPI, MongoDB Atlas and JWT", version="1.0.0", lifespan=lifespan)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(auth_router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Auth API is running", "docs": "/docs"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}