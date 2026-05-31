from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import DATABASE_URL

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_session():
    """Returns a new database session."""
    return SessionLocal()

def init_db():
    """Creates all database tables."""
    import app.models  # ensure models are imported before creating tables
    Base.metadata.create_all(bind=engine)
