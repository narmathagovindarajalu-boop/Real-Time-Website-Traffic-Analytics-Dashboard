
import json
import random
import time
import urllib.request
import urllib.error

from datetime import datetime

API_URL = "http://127.0.0.1:8000/events"

event_types = [
    "page_view",
    "click",
    "add_to_cart",
    "signup",
    "purchase"
]

pages = [
    "/home",
    "/products",
    "/about",
    "/contact",
    "/checkout"
]

traffic_sources = [
    "Google",
    "Direct",
    "Social Media",
    "Referral",
    "Email"
]

devices = ["Desktop", "Mobile", "Tablet"]

countries = [
    "India",
    "USA",
    "UK",
    "Canada",
    "Australia"
]


def generate_event(event_id):

    event_type = random.choice(event_types)

    revenue = 0

    if event_type == "purchase":
        revenue = round(random.uniform(500, 5000), 2)

    event = {
        "event_id": event_id,
        "user_id": random.randint(200, 500),
        "session_id": random.randint(501, 1000),
        "event_type": event_type,
        "page_url": random.choice(pages),
        "traffic_source": random.choice(traffic_sources),
        "device": random.choice(devices),
        "country": random.choice(countries),
        "event_timestamp": datetime.now().isoformat(),
        "revenue": revenue
    }

    return event


def send_event(event):

    data = json.dumps(event).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            result = json.loads(response.read().decode("utf-8"))

            print(
                "Event sent successfully:",
                result["event_id"],
                result["status"]
            )

    except urllib.error.HTTPError as error:
        print("API error:", error.code)
        print(error.read().decode("utf-8"))

    except Exception as error:
        print("Connection error:", error)


if __name__ == "__main__":

    print("Starting automatic website event generation...")

    start_event_id = 1002

    for event_id in range(start_event_id, start_event_id + 10):

        event = generate_event(event_id)

        send_event(event)

        time.sleep(2)

    print("Automatic event generation completed!")
