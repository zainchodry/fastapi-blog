from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, status
from app.models import *
from app.schemas import *
from app.database import *
from app import models 
from app.utils.jwt_handler import *




router = APIRouter()


@router.post("/login", response_model=Token)
def login(user:UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user or db_user.password != user.password:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Credentials")
    
    token = access_token({"sub": db_user.email})
    return {"access_token": token, "token_type":"bearer"}


@router.post("/register", response_model=UserOut)
def register(user:UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    
    new_user = models.User(username=user.username, email=user.email, password=user.password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


