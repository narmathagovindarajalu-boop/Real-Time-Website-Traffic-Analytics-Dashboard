
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Project folder location
BASE_DIR = Path(__file__).resolve().parents[1]

# Load database credentials
load_dotenv(BASE_DIR / ".env")

# Read database settings
db_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER","postgres"),
    password=os.getenv("DB_PASSWORD","Narmatha@2005"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME","website_traffic_db")
)

# Create database engine
engine = create_engine(
    db_url,
    pool_pre_ping=True
)


def test_connection():
    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT version();")
            )

            print("PostgreSQL connected successfully!")
            print(result.scalar())

            return True

    except Exception as error:
        print("Database connection failed!")
        print(error)

        return False


if __name__ == "__main__":
    test_connection()
