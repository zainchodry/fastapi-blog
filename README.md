# 📝 FastAPI Blog Platform

A **real-world Blog Platform** built with **FastAPI**.  
Includes **JWT Authentication, CRUD for Blogs, Comments, Likes, Tags, Categories, Search, Filtering, and Image Upload**.  

---

## 🚀 Features
- User Registration & JWT Login
- Blog CRUD (Create, Read, Update, Delete)
- Comments System
- Likes
- Tags & Categories
- Pagination + Filtering
- Search (by title & content)
- Image Upload for Blogs
- Admin Panel (optional)

---

## 📂 Project Structure
```
fastapi-blog/
│── app/
│   ├── main.py              # Entry point
│   ├── database.py          # Database config
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # JWT Auth
│   ├── routes/
│   │   ├── users.py         # User APIs
│   │   ├── blogs.py         # Blog APIs
│   │   ├── comments.py      # Comment APIs
│   │   ├── likes.py         # Like APIs
│   │   ├── categories.py    # Category APIs
│   │   ├── tags.py          # Tag APIs
│── uploads/                 # Uploaded images
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash
# Clone repo
git clone https://github.com/zainchodry/fastapi-blog.git
cd fastapi-blog

# Create virtual env
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate   # Windows

# Install deps
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
```

---

## 🔑 Authentication (JWT)

- Register → `/users/register`
- Login → `/users/login` → returns `access_token`
- Use token in Postman → **Authorization → Bearer Token**

---

## 📌 API Endpoints

### 👤 Users
- `POST /users/register` → Register
- `POST /users/login` → Login (JWT)

### 📝 Blogs
- `POST /blogs/` → Create blog
- `GET /blogs/` → List all (with pagination, search, filtering)
- `GET /blogs/{id}` → Get single blog
- `PUT /blogs/{id}` → Update blog (owner only)
- `DELETE /blogs/{id}` → Delete blog (owner only)

### 💬 Comments
- `POST /comments/{blog_id}` → Add comment
- `GET /comments/{blog_id}` → List comments for blog

### 👍 Likes
- `POST /likes/{blog_id}` → Like a blog
- `DELETE /likes/{blog_id}` → Unlike

### 🏷 Categories & Tags
- `POST /categories/` → Create category
- `GET /categories/` → List categories
- `POST /tags/` → Create tag
- `GET /tags/` → List tags

### 🔍 Search & Filtering
- `/blogs/?search=keyword`
- `/blogs/?category=Tech`
- `/blogs/?tags=Python,FastAPI`
- `/blogs/?skip=0&limit=10` (pagination)

### 🖼 Image Upload
- `POST /blogs/upload-image/` → Upload image for blog

---

## 🧪 Example Postman Usage

### Register
```json
POST /users/register
{
  "username": "john",
  "email": "john@example.com",
  "password": "123456"
}
```

### Login
```json
POST /users/login
{
  "email": "john@example.com",
  "password": "123456"
}
```
➡ Response:
```json
{
  "access_token": "JWT_TOKEN",
  "token_type": "bearer"
}
```

### Create Blog
```json
POST /blogs/
{
  "title": "My First Blog",
  "content": "This is my first blog post.",
  "category_id": 1,
  "tags": [1, 2]
}
```

---

## 🛠 Admin Panel (Optional)
- Use **FastAPI-Admin** or Django-Admin style panel
- Manage users, blogs, categories, tags

---

## 📌 Notes
- Use **JWT Bearer Token** in Postman for protected routes
- Pagination params: `?skip=0&limit=10`
- Image uploads stored in `/uploads/` folder

---

## 👨‍💻 Author
Made with ❤️ using **FastAPI**