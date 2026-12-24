
import pandas as pd
from pathlib import Path

from db_connection import engine, test_connection

BASE_DIR = Path(__file__).resolve().parents[1]

CSV_FILE = (
    BASE_DIR / "Data" / "processed"
    / "website_traffic_cleaned.csv"
)


def load_website_data():

    print("Starting PostgreSQL data loading...")

    if not test_connection():
        return

    if not CSV_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {CSV_FILE}"
        )

    df = pd.read_csv(CSV_FILE)

    df["event_timestamp"] = pd.to_datetime(
        df["event_timestamp"],
        errors="raise"
    )

    df.to_sql(
        name="fact_website_events",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=500
    )

    print("\nData uploaded successfully!")
    print("Records uploaded:", len(df))


if __name__ == "__main__":
    load_website_data()
