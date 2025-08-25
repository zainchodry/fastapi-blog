from sqlalchemy.orm import Session
from app.models import *
from app.database import *
from app.schemas import *
from app.utils.jwt_handler import *
from app import models 
from fastapi import APIRouter, HTTPException, Depends, status
from app import models



router = APIRouter()


@router.post("/blogs", response_model = BlogResponse)
def add_blog(blog:BlogCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    new_blog = Blog(title = blog.title, content = blog.content, author_id = current_user.id)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog



@router.get("/blogs", response_model=list[BlogResponse])
def get_all_blogs(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(Blog).offset(skip).limit(limit).all()





@router.get("/blogs/{blog_id}", response_model=BlogResponse)
def get_blog(blog_id:int, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    new_blog = db.query(models.Blog).filter(Blog.id == blog_id).first()
    return new_blog




@router.put("/blogs/{blog_id}", response_model=BlogResponse)
def update_blog(blog_id: int, blog: BlogUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    existing_blog = db.query(Blog).filter(Blog.id == blog_id, Blog.author_id == current_user.id).first()
    if not existing_blog:
        raise HTTPException(status_code=404, detail="Blog not found or not authorized")
    if blog.title:
        existing_blog.title = blog.title
    if blog.content:
        existing_blog.content = blog.content
    db.commit()
    db.refresh(existing_blog)
    return existing_blog



@router.delete("/blogs/{blog_id}")
def delete_blog(blog_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    blog = db.query(Blog).filter(Blog.id == blog_id, Blog.author_id == current_user.id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found or not authorized")
    db.delete(blog)
    db.commit()
    return {"message": "Blog deleted successfully"}


