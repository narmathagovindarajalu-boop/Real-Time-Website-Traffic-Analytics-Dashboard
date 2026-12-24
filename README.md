# 📊 Real-Time Website Traffic Analytics Dashboard

## Project Overview

The **Real-Time Website Traffic Analytics Dashboard** is a data analytics project developed using Python, PostgreSQL, FastAPI, Streamlit, and Plotly.

This project collects simulated website traffic events, performs data cleaning, stores event records in a PostgreSQL database, and displays interactive analytics through a Streamlit dashboard.

It helps analyze website performance, user activity, traffic sources, device usage, event distribution, and revenue.

## 🎯 Project Objectives

- Monitor website traffic and user activity.
- Analyze website events and visitor behavior.
- Identify popular traffic sources and pages.
- Understand device-wise and country-wise traffic.
- Track purchase events and revenue.
- Build interactive dashboards for data-driven decisions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and event generation |
| Pandas | Data cleaning and analysis |
| PostgreSQL | Database management |
| SQL | Data querying and analysis |
| FastAPI | Website event ingestion API |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pytest | Data cleaning tests |
| SQLAlchemy | Database connectivity |

## ✨ Key Features

### 1. Website Event Generation
- Generates simulated website traffic events.
- Tracks page views, clicks, signups, add-to-cart, and purchases.
- Creates user IDs and session IDs.

### 2. Data Cleaning
- Removes duplicate records.
- Handles missing values.
- Validates event types and timestamps.
- Checks revenue values.

### 3. PostgreSQL Database
- Stores website event records.
- Uses SQL queries for analytics.
- Supports structured event data storage.

### 4. FastAPI Integration
- Provides an API to receive website events.
- Supports POST requests for event ingestion.
- Saves incoming events directly into PostgreSQL.

### 5. Interactive Streamlit Dashboard

The dashboard includes four pages:

**Overview**
- Total Events
- Total Users
- Total Sessions
- Total Revenue
- Event Distribution
- Daily Website Traffic

**Traffic Analysis**
- Traffic Source Analysis
- Page Performance
- Traffic Event Trends

**Audience & Devices**
- Unique Users
- Sessions
- Device Distribution
- Country-wise Visitors

**Revenue & Events**
- Total Revenue
- Purchase Events
- Country-wise Revenue
- Event Records
- CSV Data Download

### 6. Interactive Filters
- Date Range
- Event Type
- Traffic Source
- Device
- Country
- Dashboard Refresh

## 📁 Project Structure

```text
Real_Time_Website_Traffic_Analytics/
│
├── API/
│   └── main.py
│
├── Cleaning/
│   └── data_cleaning.py
│
├── Dashboard/
│   └── app.py
│
├── Database/
│   ├── db_connection.py
│   ├── schema.sql
│   ├── load_data.py
│   └── analytics.sql
│
├── Data/
│   ├── raw/
│   │   └── website_traffic.csv
│   └── processed/
│       └── website_traffic_cleaned.csv
│
├── Ingestion/
│   ├── event_generator.py
│   └── auto_event_sender.py
│
├── Tests/
│   └── test_cleaning.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/narmathagovindarajalu-boop/Real-Time-Website-Traffic-Analytics-Dashboard.git
```

### Step 2: Navigate to Project Folder

```bash
cd Real-Time-Website-Traffic-Analytics-Dashboard
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE website_traffic_db;
```

Run the SQL commands in `Database/schema.sql` using pgAdmin Query Tool.

### Step 5: Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=website_traffic_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Do not upload `.env` to GitHub.

### Step 6: Generate Website Events

```bash
python Ingestion/event_generator.py
```

### Step 7: Clean the Data

```bash
python Cleaning/data_cleaning.py
```

### Step 8: Load Data into PostgreSQL

```bash
python Database/load_data.py
```

### Step 9: Start FastAPI

```bash
uvicorn API.main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

### Step 10: Run the Dashboard

```bash
streamlit run Dashboard/app.py
```

Dashboard URL:

`http://localhost:8501`

## 🧪 Testing

Run the data cleaning tests using:

```bash
pytest Tests/test_cleaning.py -v
```

## 📊 Project Workflow

```text
Synthetic Website Events
          ↓
Python Event Generation
          ↓
Data Cleaning with Pandas
          ↓
PostgreSQL Database
          ↓
FastAPI Event Ingestion
          ↓
SQL Analytics
          ↓
Streamlit Dashboard
          ↓
Interactive Visualizations
```

## 🚀 Future Enhancements

- Google Analytics 4 integration for actual website traffic.
- AI-powered website performance insights.
- Traffic forecasting using Machine Learning.
- Anomaly detection for unusual traffic patterns.
- Advanced user behavior analysis.
- Automated reporting and alerts.

## 💡 Project Outcome

Developed an end-to-end website traffic analytics solution that combines Python data processing, PostgreSQL database management, FastAPI event ingestion, and interactive Streamlit visualizations.

This project demonstrates practical skills in data cleaning, SQL analytics, API integration, database connectivity, dashboard development, and data visualization.

## 👩‍💻 Author

**Narmatha**

Aspiring Data Analyst

Skills: Python | SQL | Advanced Excel | Power BI | PostgreSQL | Streamlit | Data Analysis

---

⭐ If you find this project useful, consider giving the repository a star!
