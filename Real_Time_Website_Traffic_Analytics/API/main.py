
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

from Database.db_connection import engine
from sqlalchemy import text

app = FastAPI(
    title="Real-Time Website Traffic Analytics",
    description="Website traffic event collection API",
    version="1.0.0"
)


class WebsiteEvent(BaseModel):
    event_id: int
    user_id: int
    session_id: int
    event_type: str
    page_url: Optional[str] = None
    traffic_source: Optional[str] = None
    device: Optional[str] = None
    country: Optional[str] = None
    event_timestamp: datetime
    revenue: float = 0


@app.get("/")
def home():
    return {
        "message": "Website Traffic Analytics API is running!",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/events")
def receive_event(event: WebsiteEvent):

    query = text("""
        INSERT INTO fact_website_events (
            event_id, user_id, session_id, event_type,
            page_url, traffic_source, device, country,
            event_timestamp, revenue
        )
        VALUES (
            :event_id, :user_id, :session_id, :event_type,
            :page_url, :traffic_source, :device, :country,
            :event_timestamp, :revenue
        )
    """)

    try:
        with engine.begin() as connection:
            connection.execute(
                query,
                event.model_dump()
            )

        return {
            "message": "Website event saved successfully!",
            "event_id": event.event_id,
            "status": "success"
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
