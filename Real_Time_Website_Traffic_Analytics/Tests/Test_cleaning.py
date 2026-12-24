
import pandas as pd
import pytest
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = (
    BASE_DIR /
    "Data" /
    "processed" /
    "website_traffic_cleaned.csv"
)

# Load cleaned dataset
@pytest.fixture
def df():
    assert DATA_FILE.exists(), "Cleaned dataset not found!"
    return pd.read_csv(DATA_FILE)


# Test 1: Dataset existence
def test_dataset_exists():
    assert DATA_FILE.exists()


# Test 2: Required columns
def test_required_columns(df):
    required = [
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

    for column in required:
        assert column in df.columns


# Test 3: No missing values
def test_missing_values(df):
    assert df.isnull().sum().sum() == 0


# Test 4: No duplicate event IDs
def test_duplicate_events(df):
    assert df["event_id"].is_unique


# Test 5: Valid event types
def test_event_types(df):
    valid_events = [
        "page_view",
        "click",
        "add_to_cart",
        "purchase",
        "signup"
    ]

    assert df["event_type"].isin(valid_events).all()


# Test 6: Positive user IDs
def test_user_ids(df):
    assert (df["user_id"] > 0).all()


# Test 7: Positive session IDs
def test_session_ids(df):
    assert (df["session_id"] > 0).all()


# Test 8: Revenue validation
def test_revenue(df):
    assert (df["revenue"] >= 0).all()


# Test 9: Timestamp validation
def test_timestamp(df):
    timestamps = pd.to_datetime(
        df["event_timestamp"],
        errors="coerce"
    )

    assert timestamps.notnull().all()


# Test 10: Dataset is not empty
def test_dataset_not_empty(df):
    assert len(df) > 0


# Test 11: Purchase revenue validation
def test_purchase_revenue(df):
    purchases = df[df["event_type"] == "purchase"]

    assert (purchases["revenue"] > 0).all()
