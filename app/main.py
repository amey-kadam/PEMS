from fastapi import FastAPI
from app.db.database import sync_schema
from app.models import Expense, MonthlyTarget, Project
from app.core.config import settings
from app.routers.dashboard import router as dashboard_router
from app.routers.expense import router as expense_router
from app.routers.project import router as project_router
from app.routers.target import router as target_router

app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)
app.include_router(project_router)
app.include_router(expense_router)
app.include_router(target_router)
app.include_router(dashboard_router)


@app.on_event("startup")
def on_startup():
    sync_schema()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/")
def read_root():
    return {"message": f"Welcome to {settings.PROJECT_NAME}"}
