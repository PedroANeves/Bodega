from sqlalchemy import Column, Float, Integer, String
from sqlalchemy.orm import declarative_base

from src.database import engine

Base = declarative_base()

# create tables
Base.metadata.create_all(bind=engine)


# --- MODELS ---
class Item(Base):  # type: ignore
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float)
    quantity = Column(Integer)
