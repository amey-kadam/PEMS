from sqlalchemy import create_engine
from sqlalchemy import inspect, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from pathlib import Path
from app.core.config import settings

SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL

# Resolve relative sqlite path to absolute
if SQLALCHEMY_DATABASE_URL.startswith("sqlite:///."):
    db_path = Path(__file__).parent.parent.parent / "sql_app.db"
    SQLALCHEMY_DATABASE_URL = f"sqlite:///{db_path}"

if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def sync_schema() -> None:
    # Import models here so all tables are registered before create_all runs.
    from app import models  # noqa: F401

    Base.metadata.create_all(bind=engine)

    inspector = inspect(engine)
    table_names = set(inspector.get_table_names())
    if "projects" not in table_names:
        return

    columns = {column["name"] for column in inspector.get_columns("projects")}
    statements: list[str] = []

    if "revenue_value" not in columns:
        statements.append(
            "ALTER TABLE projects ADD COLUMN revenue_value DOUBLE PRECISION NOT NULL DEFAULT 0"
        )
    if "cost_amount" not in columns:
        statements.append(
            "ALTER TABLE projects ADD COLUMN cost_amount DOUBLE PRECISION"
        )

    if not statements:
        return

    with engine.begin() as connection:
        for statement in statements:
            connection.execute(text(statement))

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
