from sqlalchemy.orm import Session
from app.models import *
from app.schemas import *
from app.database import *
from app import models 
from app.utils.jwt_handler import *
from fastapi import APIRouter, HTTPException, status, Depends



router = APIRouter()


@router.post("/comments/{blog_id}", response_model=CommentResponse)
def add_comment(blog_id:int, comment:CommentCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    existing_comment = db.query(Comment).filter(Blog.id == blog_id).first()
    if not existing_comment:
        raise HTTPException(status_code=404, detail = "Blog Not Found")
    
    new_comment = Comment(content = comment.content, user_id = current_user.id, blog_id = blog_id)

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return new_comment



@router.post("/like/{blog_id}", response_model=LikeResponse)
def add_like(blog_id:int, db:Session = Depends(get_db), current_user : User = Depends(get_current_user)):
    blog = db.query(Like).filter(Like.blog_id == blog_id).first()
    if not blog:
        raise HTTPException(status_code = 404, detail = "Blog Not Found")
    
    existing_like = db.query(Like).filter(Like.blog_id == blog_id, Like.user_id == current_user.id)
    if existing_like:
        raise HTTPException(status_code=400, detail="Already liked")
    
    new_like = models.Like(user_id=current_user.id, blog_id=blog_id)
    db.add(new_like)
    db.commit()
    db.refresh(new_like)
    return new_like



@router.post("/tags", response_model=TagResponse)
def create_tag(tag:TagCreate, db: Session = Depends(get_db)):
    new_tag = models.Tag(name=tag.name)
    db.add(new_tag)
    db.commit()
    db.refresh(new_tag)
    return new_tag

@router.post("/categories", response_model=CategoryResponse)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    new_category = models.Category(name=category.name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category


@router.get("/", response_model=list[BlogResponse])
def list_blogs(skip: int = 0, limit: int = 10, category_id: int = None, tag_id: int = None, db: Session = Depends(get_db)):
    query = db.query(models.Blog)
    if category_id:
        query = query.filter(models.Blog.category_id == category_id)
    if tag_id:
        query = query.join(models.Blog.tags).filter(models.Tag.id == tag_id)
    blogs = query.offset(skip).limit(limit).all()
    return blogs

