from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from auth import create_access_token, hash_password, verify_password, decode_token
from database import fake_users_db
from schemas import UserCreate, User, Token

router = APIRouter()
security = HTTPBearer()

@router.post("/signup")
def signup(user: UserCreate):
    if user.username in fake_users_db:
        raise HTTPException(status_code=400, detail="User already exists")
    fake_users_db[user.username] = hash_password(user.password)
    return {"msg": "User created successfully"}

@router.post("/login", response_model=Token)
def login(user: UserCreate):
    stored_password = fake_users_db.get(user.username)
    if not stored_password or not verify_password(user.password, stored_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.username})
    return {"access_token": token}

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    token = credentials.credentials
    username = decode_token(token)
    if username is None or username not in fake_users_db:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return username

@router.get("/users/me", response_model=User)
def read_me(username: str = Depends(get_current_user)):
    return {"username": username}
