from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime





class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str


class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr

    class Config:
        orm_mode = True



class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"




class BlogBase(BaseModel):
    title: str
    content: str



class BlogCreate(BlogBase):
    pass


class BlogUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class BlogResponse(BlogBase):
    id: int
    created_at: datetime
    author_id: int
    image: Optional[str]

    class Config:
        orm_mode = True



class CommentCreate(BaseModel):
    content: str


class CommentResponse(BaseModel):
    id: int
    content: str
    user_id: int
    blog_id: int
    class Config:
        orm_mode = True


class LikeResponse(BaseModel):
    id: int
    user_id: int
    blog_id: int
    class Config:
        orm_mode = True


class TagCreate(BaseModel):
    name: str


class TagResponse(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True


class CategoryCreate(BaseModel):
    name: str


class CategoryResponse(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True


