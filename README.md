# FastAPI Backend Starter Template

A minimal but clean starter project for FastAPI with SQLAlchemy, Pydantic, and SQLite.

## 📁 Project Structure

```
app/
├── main.py          # Entry point
├── core/            # Configuration
├── db/              # Database session & engine
├── models/          # SQLAlchemy models
├── schemas/         # Pydantic schemas
├── routers/         # API Routers
│   └── api/         # Versioned or modular API layer
├── services/        # Business logic
├── utils/           # Utility functions
└── ...
```

## 🚀 Setup Steps

1. **Clone the repository** (or copy the files).
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure environment variables**:
   - Rename `.env.example` to `.env` or just use the generated `.env`.
   - Update `DATABASE_URL` if necessary.

## 🏃 Running the Server

Start the development server with `uvicorn`:

```bash
uvicorn app.main:app --reload
```

- **Health Check**: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)
- **Interactive Docs**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **Redoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🛠 Adding New Modules

To add a new feature (e.g., `projects`):
1. Create a model in `app/models/`.
2. Create a schema in `app/schemas/`.
3. Create a service in `app/services/`.
4. Create a router in `app/routers/api/` and include it in `app/main.py`.
