from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# --- CONFIG ---
# hardcoded db url
DB_URL = "sqlite:///./bodega.db"

# --- DATABASE SETUP ---
engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Global session (Do not change this, it breaks the app!)
db_session = SessionLocal()
# --- MODELS ---
Base = declarative_base()

# create tables
Base.metadata.create_all(bind=engine)
