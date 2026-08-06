# 🔐 FastAPI Authentication API with Supabase

A secure authentication API built with **FastAPI** and **Supabase Auth**. This project demonstrates user authentication using JWT Bearer tokens, protected routes, reusable authentication dependencies, logout functionality, and interactive API documentation with Swagger UI.

---

## 🚀 Features

- User Signup
- User Login
- JWT Bearer Authentication
- Protected Routes
- Reusable Authentication Dependency
- User Logout
- Interactive Swagger UI with Bearer Authentication
- Environment Variable Configuration
- Ready for Local Development

---

## 🛠️ Tech Stack

- **Python 3.11**
- **FastAPI**
- **Supabase Authentication**
- **Uvicorn**
- **Pydantic**
- **python-dotenv**

---

## 📂 Project Structure

```text
week4-auth-login-protect/
│
├── main.py
├── auth.py
├── schemas.py
├── supabase_client.py
├── requirements.txt
├── .gitignore
├── .env.example
├── README.md
└── Screenshot/
    └── swagger-ui.png.png
```

> **Note:** `.env` is intentionally excluded from Git to protect API keys and secrets.

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/areebamalik2007-ui/week4-auth-Supabase

cd YOUR_REPOSITORY
```

### 2. Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a file named:

```text
.env
```

Add your Supabase credentials:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_anon_key
```

You can obtain these values from your Supabase project dashboard.

---

## ▶️ Run the application

```bash
uvicorn main:app --reload
```

Server:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

# 🔐 Authentication

Protected endpoints require a **JWT Bearer Token**.

### Login

Call:

```
POST /auth/login
```

Copy the returned `access_token`.

In Swagger UI:

1. Click **Authorize**
2. Paste the access token
3. Click **Authorize**
4. Test protected endpoints

---

# 📚 API Reference

| Method | Endpoint | Description | Authentication |
|----------|----------------------|--------------------------|----------------|
| GET | `/` | Root endpoint | ❌ No |
| GET | `/public/info` | Public information | ❌ No |
| POST | `/auth/signup` | Register a new user | ❌ No |
| POST | `/auth/login` | Login user | ❌ No |
| POST | `/auth/logout` | Logout current user | ✅ Yes |
| GET | `/protected/profile` | Get authenticated user's profile | ✅ Yes |
| GET | `/protected/dashboard` | Sample protected dashboard | ✅ Yes |

---

# 🧪 Example Request

Login

```bash
curl.exe -X POST "http://127.0.0.1:8000/auth/login" ^
-H "Content-Type: application/json" ^
-d "{\"email\":\"example@email.com\",\"password\":\"password123\"}"
```

Protected Profile

```bash
curl.exe -X GET "http://127.0.0.1:8000/protected/profile" ^
-H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

# 📸 Swagger UI

Interactive API documentation with JWT Bearer authentication.

> Add your screenshot here.

```text
images/swagger-ui.png
```

Example:

```markdown
![Swagger UI](Screenshot/swagger-ui.png.png)
```

---

# 🔒 Security

- Environment variables are stored in a `.env` file.
- `.env` is excluded using `.gitignore`.
- JWT Bearer authentication secures protected endpoints.
- Authentication logic is centralized using a reusable FastAPI dependency.

---

# 👩‍💻 Author

**Areeba Malik**

Backend Authentication API built as part of the FlyRank Backend AI Engineer Internship.