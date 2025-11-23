from fastapi import APIRouter, HTTPException, status, Depends
from datetime import datetime
from bson import ObjectId

from app.schemas.user import (
    UserRegister, UserLogin, TokenRefresh,
    UserResponse, TokenResponse, MessageResponse, UserWithTokens
)
from app.database import get_users_collection, get_tokens_collection
from app.utils.password import hash_password, verify_password
from app.utils.jwt import create_access_token, create_refresh_token, decode_token, get_token_expiry, get_current_user
from app.config import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserWithTokens, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserRegister):
    users_collection = get_users_collection()
    tokens_collection = get_tokens_collection()
    
    existing_user = await users_collection.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    
    hashed_password = hash_password(user_data.password)
    new_user = {
        "name": user_data.name,
        "email": user_data.email,
        "password": hashed_password,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    result = await users_collection.insert_one(new_user)
    user_id = str(result.inserted_id)
    
    access_token = create_access_token(data={"sub": user_id})
    refresh_token = create_refresh_token(data={"sub": user_id})
    
    await tokens_collection.insert_one({
        "user_id": user_id, "token": refresh_token,
        "expires_at": get_token_expiry(days=settings.refresh_token_expire_days),
        "created_at": datetime.utcnow(), "is_revoked": False
    })
    
    return {
        "user": {"id": user_id, "name": new_user["name"], "email": new_user["email"], "created_at": new_user["created_at"]},
        "tokens": {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}
    }

@router.post("/login", response_model=UserWithTokens)
async def login(user_data: UserLogin):
    users_collection = get_users_collection()
    tokens_collection = get_tokens_collection()
    
    user = await users_collection.find_one({"email": user_data.email})
    if not user or not verify_password(user_data.password, user["password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    
    user_id = str(user["_id"])
    access_token = create_access_token(data={"sub": user_id})
    refresh_token = create_refresh_token(data={"sub": user_id})
    
    await tokens_collection.insert_one({
        "user_id": user_id, "token": refresh_token,
        "expires_at": get_token_expiry(days=settings.refresh_token_expire_days),
        "created_at": datetime.utcnow(), "is_revoked": False
    })
    
    return {
        "user": {"id": user_id, "name": user["name"], "email": user["email"], "created_at": user["created_at"]},
        "tokens": {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}
    }

@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(token_data: TokenRefresh):
    tokens_collection = get_tokens_collection()
    
    payload = decode_token(token_data.refresh_token)
    if not payload or payload.get("type") != "refresh":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")
    
    stored_token = await tokens_collection.find_one({"token": token_data.refresh_token, "is_revoked": False})
    if not stored_token or stored_token["expires_at"] < datetime.utcnow():
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token not found or expired")
    
    user_id = payload.get("sub")
    await tokens_collection.update_one({"_id": stored_token["_id"]}, {"$set": {"is_revoked": True}})
    
    new_access_token = create_access_token(data={"sub": user_id})
    new_refresh_token = create_refresh_token(data={"sub": user_id})
    
    await tokens_collection.insert_one({
        "user_id": user_id, "token": new_refresh_token,
        "expires_at": get_token_expiry(days=settings.refresh_token_expire_days),
        "created_at": datetime.utcnow(), "is_revoked": False
    })
    
    return {"access_token": new_access_token, "refresh_token": new_refresh_token, "token_type": "bearer"}

@router.post("/logout", response_model=MessageResponse)
async def logout(token_data: TokenRefresh):
    tokens_collection = get_tokens_collection()
    await tokens_collection.update_one({"token": token_data.refresh_token}, {"$set": {"is_revoked": True}})
    return {"message": "Successfully logged out"}

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: dict = Depends(get_current_user)):
    return {"id": str(current_user["_id"]), "name": current_user["name"], "email": current_user["email"], "created_at": current_user["created_at"]}
