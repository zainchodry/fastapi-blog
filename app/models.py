from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Table
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key = True)
    username = Column(String, nullable = False)
    email = Column(String, nullable = False, unique = True)
    password = Column(String, nullable = False)

    blogs = relationship("Blog", back_populates="author")



blog_tag = Table(
    'blog_tag',
    Base.metadata,
    Column('blog_id', Integer, ForeignKey('blogs.id')),
    Column('tag_id', Integer, ForeignKey('tags.id'))
)




class Blog(Base):
    __tablename__ = "blogs"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(Text)
    image = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    author_id = Column(Integer, ForeignKey("users.id"))
    image_url = Column(String, nullable=True)
    author = relationship("User", back_populates="blogs")

    comments = relationship("Comment", back_populates="blog")
    likes = relationship("Like", back_populates="blog")
    tags = relationship("Tag", secondary=blog_tag, back_populates="blogs")
    category_id = Column(Integer, ForeignKey('categories.id'))




class Comment(Base):
    __tablename__ = 'comments'
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'))
    blog_id = Column(Integer, ForeignKey('blogs.id'))

    user = relationship("User")
    blog = relationship("Blog", back_populates="comments")



class Like(Base):
    __tablename__ = 'likes'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    blog_id = Column(Integer, ForeignKey('blogs.id'))

    user = relationship("User")
    blog = relationship("Blog", back_populates="likes")


class Tag(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True)
    blogs = relationship("Blog", secondary=blog_tag, back_populates="tags")


class Category(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True)
    blogs = relationship("Blog", backref="category")


