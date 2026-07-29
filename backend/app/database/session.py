from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database.config import DatabaseConfig


engine = create_engine(
    DatabaseConfig.DATABASE_URL,
    echo=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)