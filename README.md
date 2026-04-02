# 🤖 AI Assistant Backend

A production-ready **FastAPI** backend for an AI-powered chat assistant — featuring user authentication with email verification, real-time AI responses over WebSocket, and PostgreSQL persistence. Powered by **Groq's LLaMA 3.1** model.

---

## ✨ Features

- 🔐 **Authentication** — Signup, login, email verification, and password reset via JWT tokens
- 🛡️ **Security** — Bcrypt password hashing, OAuth2 bearer tokens, unverified user blocking
- 🤖 **AI Chat** — Send queries and get responses powered by Groq's `llama-3.1-8b-instant` model
- ⚡ **WebSocket Streaming** — Real-time AI responses over an authenticated WebSocket connection
- 🗄️ **PostgreSQL** — Persistent storage for users and AI query history via SQLAlchemy
- 📧 **Email** — SMTP-based verification and password reset emails
- 🐳 **Docker Ready** — Full `docker-compose` setup with PostgreSQL + FastAPI services
- 📋 **Structured Logging** — Application-wide logging with custom logger

---

## 🛠️ Tech Stack

| Layer        | Technology                            |
|--------------|---------------------------------------|
| Framework    | FastAPI                               |
| AI Provider  | Groq (`llama-3.1-8b-instant`)         |
| Database     | PostgreSQL + SQLAlchemy ORM           |
| Auth         | JWT (python-jose) + Passlib (bcrypt)  |
| Email        | aiosmtplib                            |
| Validation   | Pydantic v2                           |
| Server       | Uvicorn (ASGI)                        |
| Container    | Docker + Docker Compose               |

---

## 📁 Project Structure

```
AI Assistant Backend/
├── main.py                     # Entry point (uvicorn runner)
├── requirements.txt            # Python dependencies
├── dockerfile                  # Docker image definition
├── docker-compose.yml          # Multi-service Docker setup
├── .env                        # Environment variables (not committed)
├── .gitignore
├── logs/                       # Application log files
└── src/
    ├── app.py                  # FastAPI app factory + middleware
    ├── api/
    │   ├── dependencies.py     # Auth dependency (get_current_user)
    │   └── routes/
    │       ├── auth.py         # Signup, login, verify, forgot-password
    │       ├── ai_query.py     # AI query (REST + WebSocket)
    │       └── health.py       # Health check endpoint
    ├── core/
    │   ├── config.py           # Pydantic settings (reads .env)
    │   ├── security.py         # JWT + password hashing utilities
    │   ├── email_utils.py      # Email sending helpers
    │   └── logging.py          # Logger configuration
    ├── db/
    │   ├── database.py         # SQLAlchemy engine + session
    │   └── models/             # ORM models (User, AIQuery)
    ├── schemas/
    │   ├── user.py             # Pydantic request/response schemas
    │   └── token.py            # Token schema
    └── services/
        ├── ai_service.py       # Groq API integration
        └── websocket_manager.py # WebSocket connection manager
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL (or use Docker)
- A [Groq API key](https://console.groq.com/)
- An SMTP email account (e.g. Gmail)

---

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd "AI Assistant Backend"
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # Linux/macOS
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
# Database
DB_URL=postgresql://postgres:yourpassword@localhost:5432/ai_assistant

# Security
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Email (SMTP)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASS=your-app-password
SMTP_FROM=your-email@gmail.com

# Groq AI
GROQ_API_KEY=your-groq-api-key

# Base URL (used in email links)
BASE_URL=http://localhost:8000
```

### 5. Run the Application

```bash
python main.py
```

The API will be available at **http://localhost:8000**

Interactive API docs: **http://localhost:8000/docs**

---

## 🐳 Running with Docker

The easiest way to run the full stack (API + PostgreSQL) is with Docker Compose.

```bash
docker-compose up --build
```

This starts:
- **PostgreSQL** on port `5432`
- **FastAPI API** on port `8000`

> Make sure your `.env` file is present in the root directory before running.

To stop:
```bash
docker-compose down
```

To stop and remove volumes (wipes database):
```bash
docker-compose down -v
```

---

## 📡 API Endpoints

### 🏥 Health

| Method | Endpoint   | Description        |
|--------|------------|--------------------|
| GET    | `/health`  | Health check       |

### 🔐 Authentication — `/auth`

| Method | Endpoint                       | Description                        |
|--------|--------------------------------|------------------------------------|
| POST   | `/auth/signup`                 | Register a new user                |
| POST   | `/auth/login`                  | Login and receive JWT token        |
| GET    | `/auth/verify?token=<token>`   | Verify email via link              |
| POST   | `/auth/resend-verification`    | Resend email verification link     |
| POST   | `/auth/forgot-password`        | Send password reset email          |

### 🤖 AI — `/ai`

| Method    | Endpoint      | Auth Required | Description                                |
|-----------|---------------|---------------|--------------------------------------------|
| POST      | `/ai/query`   | ✅ Bearer JWT | Send a query and get an AI response        |
| WebSocket | `/ai/stream`  | ✅ JWT in msg | Stream real-time AI responses via WebSocket|

---

## 🔌 WebSocket Usage

Connect to `ws://localhost:8000/ai/stream`, then send an authentication frame first:

```json
{ "token": "<your-jwt-token>" }
```

After that, send query frames:

```json
{ "query": "Explain quantum computing in simple terms" }
```

You'll receive AI responses in real time. A test script is available at [`ws_test.py`](ws_test.py).

---

## 🔒 Security Notes

- Passwords are hashed with **bcrypt** via Passlib
- JWTs are signed with `HS256` using the `SECRET_KEY`
- Email must be **verified** before login is allowed
- WebSocket connections are authenticated via JWT on the first message
- Change `SECRET_KEY` and all credentials before deploying to production

---

## 📋 Environment Variables Reference

| Variable                    | Description                              | Required |
|-----------------------------|------------------------------------------|----------|
| `DB_URL`                    | PostgreSQL connection string             | ✅       |
| `SECRET_KEY`                | JWT signing secret                       | ✅       |
| `ALGORITHM`                 | JWT algorithm (default: `HS256`)         | ✅       |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry in minutes                | ✅       |
| `SMTP_HOST`                 | SMTP server hostname                     | ✅       |
| `SMTP_PORT`                 | SMTP server port (e.g. `587`)            | ✅       |
| `SMTP_USER`                 | SMTP username / email                    | ✅       |
| `SMTP_PASS`                 | SMTP password or app password            | ✅       |
| `SMTP_FROM`                 | From address for emails                  | ✅       |
| `GROQ_API_KEY`              | API key from [Groq Console](https://console.groq.com/) | ✅ |
| `BASE_URL`                  | Public base URL (used in email links)    | ✅       |

---

## 📦 Dependencies

```
fastapi==0.109.0
uvicorn[standard]==0.27.0
sqlalchemy==2.0.25
psycopg2-binary==2.9.9
pydantic[email]==2.5.3
pydantic-settings==2.1.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
bcrypt==4.1.2
python-multipart==0.0.6
websockets==12.0
aiosmtplib==3.0.1
python-dotenv==1.0.0
groq
```

---
