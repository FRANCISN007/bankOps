from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from pathlib import Path
import os

# Path to the .env inside app/
BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

print("Loading .env from:", ENV_PATH)

# Load env
load_dotenv(dotenv_path=ENV_PATH)

# Read D_URL
D_URL = os.getenv("D_URL")
print("Loaded D_URL:", D_URL)

if not D_URL:
    raise ValueError("❌ D_URL not found! Make sure .env is in the app/ folder.")

# Create engine
engine = create_engine(D_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
