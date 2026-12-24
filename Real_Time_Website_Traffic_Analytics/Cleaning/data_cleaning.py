
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Input and output paths
RAW_FILE = BASE_DIR / "Data" / "raw" / "website_traffic.csv"

PROCESSED_DIR = BASE_DIR / "Data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

CLEAN_FILE = PROCESSED_DIR / "website_traffic_cleaned.csv"

# Required columns
required_columns = [
    "event_id",
    "user_id",
    "session_id",
    "event_type",
    "page_url",
    "traffic_source",
    "device",
    "country",
    "event_timestamp",
    "revenue"
]


def clean_website_data():

    print("\n===== WEBSITE DATA CLEANING STARTED =====")

    # 1. Load raw dataset
    df = pd.read_csv(RAW_FILE)

    original_rows = len(df)

    print("\nOriginal records:", original_rows)

    # 2. Check required columns
    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # 3. Remove duplicate event IDs
    df = df.drop_duplicates(
        subset=["event_id"],
        keep="first"
    )

    duplicate_count = original_rows - len(df)

    # 4. Handle missing values
    missing_before = df.isnull().sum().sum()

    # Remove rows without essential identifiers
    df = df.dropna(
        subset=["event_id", "user_id", "session_id"]
    )

    # Fill missing categorical values
    categorical_columns = [
        "event_type",
        "page_url",
        "traffic_source",
        "device",
        "country"
    ]

    for col in categorical_columns:
        df[col] = df[col].fillna("Unknown")

    # 5. Convert data types
    df["event_id"] = pd.to_numeric(
        df["event_id"], errors="coerce"
    )

    df["user_id"] = pd.to_numeric(
        df["user_id"], errors="coerce"
    )

    df["session_id"] = pd.to_numeric(
        df["session_id"], errors="coerce"
    )

    df["revenue"] = pd.to_numeric(
        df["revenue"], errors="coerce"
    )

    df["event_timestamp"] = pd.to_datetime(
        df["event_timestamp"], errors="coerce"
    )

    # 6. Remove invalid essential records
    df = df.dropna(
        subset=[
            "event_id",
            "user_id",
            "session_id",
            "event_timestamp"
        ]
    )

    # 7. Handle invalid revenue
    df["revenue"] = df["revenue"].fillna(0)

    # Negative revenue is invalid for this sample dataset
    df.loc[df["revenue"] < 0, "revenue"] = 0

    # 8. Standardize text values
    for col in categorical_columns:
        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
        )

    # 9. Remove invalid IDs
    df = df[
        (df["event_id"] > 0) &
        (df["user_id"] > 0) &
        (df["session_id"] > 0)
    ]

    # 10. Validate event types
    valid_events = [
        "page_view",
        "click",
        "add_to_cart",
        "purchase",
        "signup"
    ]

    df = df[df["event_type"].isin(valid_events)]

    # 11. Save cleaned dataset
    df.to_csv(CLEAN_FILE, index=False)

    # 12. Data quality report
    print("\n===== DATA CLEANING REPORT =====")

    print("Original records:", original_rows)
    print("Duplicate IDs removed:", duplicate_count)
    print("Records after cleaning:", len(df))
    print("Records removed:", original_rows - len(df))

    print("\nMissing values after cleaning:")
    print(df.isnull().sum())

    print("\nUnique visitors:", df["user_id"].nunique())
    print("Unique sessions:", df["session_id"].nunique())

    print("Total revenue:", round(df["revenue"].sum(), 2))

    print("\nEvent distribution:")
    print(df["event_type"].value_counts())

    print("\nCleaned dataset saved successfully!")
    print(CLEAN_FILE)

    return df


if __name__ == "__main__":
    clean_website_data()
