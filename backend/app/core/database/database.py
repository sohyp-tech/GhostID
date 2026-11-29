from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.core.config import settings

DB_URL = settings.db_url

class Base(DeclarativeBase):
    pass

engine = create_engine( DB_URL )

LocalSession = sessionmaker(autocommit = False, autoflush = False, bind = engine)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()