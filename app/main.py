from fastapi import FastAPI
from app.routes import users,extras,blogs,uploads
from app.database import engine, Base

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(extras.router)
app.include_router(blogs.router)
app.include_router(uploads.router)
