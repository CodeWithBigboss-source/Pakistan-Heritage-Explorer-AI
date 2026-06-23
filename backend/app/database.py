"""
database.py
------------
Sets up the SQLAlchemy database connection.

We use SQLite here instead of PostgreSQL (which the original spec called for)
because SQLite needs zero setup - it's just a file on disk (heritage.db).
This is identical to the pattern used in the PakBot project.

If we ever wanted to swap to PostgreSQL later, we'd only need to change
the DATABASE_URL below and install psycopg2 - none of the model code changes.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite file will be created at backend/heritage.db
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # backend/
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'heritage.db')}"

# connect_args is SQLite-specific: by default SQLite only allows one thread
# to talk to it. FastAPI can use multiple threads per request, so we disable
# that check. This is a well-known SQLite + FastAPI requirement.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal is a factory: every request will create its own DB session
# from this factory, use it, then close it.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the parent class our table models (in models.py) will inherit from.
# SQLAlchemy uses this to know which Python classes map to which DB tables.
Base = declarative_base()


def get_db():
    """
    Dependency function for FastAPI routes.
    Opens a DB session, hands it to the route, then closes it when done -
    even if the route raises an error. FastAPI calls this automatically
    when a route declares `db: Session = Depends(get_db)`.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()