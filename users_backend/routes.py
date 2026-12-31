
from fastapi import APIRouter, Depends, HTTPException, status, Query
from datetime import date
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session
from .database import get_db_users
from .schemas import UserCreate, UserResponse
from . import models, cache_client
from pwdlib import PasswordHash
password_hash=PasswordHash.recommended()



router = APIRouter(prefix="/users", tags=["User Info Database"])

#post new user
@router.post("/create_user", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_input: UserCreate, db: Session = Depends(get_db_users)):
    hashed = password_hash.hash(user_input.password)
    
#post login to check email/password against hash, return token proving person is

#update modifying user once logged in

#delete profile 

#get user profile

#get user book list

#post add book to users list

#get user book list

#patch update a book on list (status, progress %, dates/mark complete)

#delete book from user list