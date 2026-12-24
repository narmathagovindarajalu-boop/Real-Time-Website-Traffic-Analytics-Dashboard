
import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

# Get project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Dataset output directory
OUTPUT_DIR = BASE_DIR / "Data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "website_traffic.csv"

# Website event details
event_types = [
    "page_view",
    "click",
    "add_to_cart",
    "purchase",
    "signup"
]

pages = [
    "/", "/products", "/about",
    "/contact", "/checkout", "/blog"
]

sources = [
    "Google", "Direct", "Instagram",
    "Facebook", "Referral"
]

devices = ["Desktop", "Mobile", "Tablet"]

countries = [
    "India", "USA", "UK", "Canada", "Germany"
]

records = []

# Generate 1000 website events
for i in range(1000):

    event_type = random.choices(
        event_types,
        weights=[50, 20, 12, 8, 10]
    )[0]

    revenue = (
        round(random.uniform(500, 5000), 2)
        if event_type == "purchase"
        else 0
    )

    records.append({
        "event_id": i + 1,
        "user_id": random.randint(100, 300),
        "session_id": random.randint(1000, 1500),
        "event_type": event_type,
        "page_url": random.choice(pages),
        "traffic_source": random.choice(sources),
        "device": random.choice(devices),
        "country": random.choice(countries),
        "event_timestamp": (
            datetime.now() -
            timedelta(minutes=random.randint(0, 10000))
        ),
        "revenue": revenue
    })

# Convert into DataFrame
df = pd.DataFrame(records)

# Save CSV dataset
df.to_csv(OUTPUT_FILE, index=False)

# Display results
print("===================================")
print("WEBSITE TRAFFIC DATASET GENERATED")
print("===================================")

print("Total Events:", len(df))
print("Total Users:", df["user_id"].nunique())
print("Total Sessions:", df["session_id"].nunique())
print("Total Revenue:", df["revenue"].sum())

print("\nEvent Distribution:")
print(df["event_type"].value_counts())

print("\nDataset Preview:")
print(df.head())

print("\nDataset saved at:", OUTPUT_FILE)
