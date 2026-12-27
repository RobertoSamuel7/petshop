from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

from app.config import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

class Base(DeclarativeBase):
    pass