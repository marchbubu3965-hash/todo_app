from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings

# SQLAlchemy 2.x style engine
engine = create_engine(settings.DATABASE_URL, future=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

Base = declarative_base()

# 依需要提供一個依賴注入用的 get_db
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

