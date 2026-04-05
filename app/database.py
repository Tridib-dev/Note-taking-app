from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


DB_URL = "postgresql+psycopg2://postgres:1234567890@localhost:5432/notesdb"
engine = create_engine(DB_URL, echo=True)
Base = declarative_base()
session = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
