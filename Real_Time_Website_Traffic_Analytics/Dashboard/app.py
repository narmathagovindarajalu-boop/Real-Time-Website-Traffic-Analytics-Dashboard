
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import text

from Database.db_connection import engine

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Website Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------
# CUSTOM DESIGN AND BACKGROUND
# -----------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #172337;
}

[data-testid="stSidebar"] * {
    color: #F1F5F9;
}

h1, h2, h3 {
    color: #FFFFFF;
}

div[data-testid="stMetric"] {
    background-color: #1C2A3D;
    border: 1px solid #30445F;
    padding: 18px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #A8B7CC;
}

div[data-testid="stMetricValue"] {
    color: #27C4B8;
}

.stButton > button {
    background-color: #159D99;
    color: white;
    border-radius: 8px;
    border: none;
}

.stButton > button:hover {
    background-color: #117F7C;
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #30445F;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# HEADER
# -----------------------------------

st.title("📊 Real-Time Website Traffic Analytics")
st.caption("Monitor website performance, visitors, traffic sources and revenue.")

# -----------------------------------
# LOAD POSTGRESQL DATA
# -----------------------------------

@st.cache_data(ttl=10)
def load_data():

    query = text("""
        SELECT *
        FROM fact_website_events
        ORDER BY event_timestamp DESC
    """)

    with engine.connect() as connection:
        df = pd.read_sql_query(query, connection)

    df["event_timestamp"] = pd.to_datetime(
        df["event_timestamp"]
    )

    df["revenue"] = pd.to_numeric(
        df["revenue"], errors="coerce"
    ).fillna(0)

    return df


# -----------------------------------
# REFRESH DATA
# -----------------------------------

if st.sidebar.button("🔄 Refresh Dashboard", width="stretch"):
    load_data.clear()
    st.rerun()

try:

    df = load_data()

    if df.empty:
        st.warning("No website events found in the database.")
        st.stop()

    # -----------------------------------
    # SIDEBAR NAVIGATION
    # -----------------------------------

    st.sidebar.title("🌐 Analytics Menu")

    page = st.sidebar.radio(
        "Select Dashboard Page",
        [
            "🏠 Overview",
            "📈 Traffic Analysis",
            "👥 Audience & Devices",
            "💰 Revenue & Events"
        ]
    )

    st.sidebar.divider()
    st.sidebar.subheader("Dashboard Filters")

    # Date filter
    min_date = df["event_timestamp"].min().date()
    max_date = df["event_timestamp"].max().date()

    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

        start_date, end_date = date_range

        filtered_df = df[
            (df["event_timestamp"].dt.date >= start_date) &
            (df["event_timestamp"].dt.date <= end_date)
        ].copy()

    else:
        filtered_df = df.copy()

    # Other filters
    event_options = sorted(filtered_df["event_type"].dropna().unique())
    source_options = sorted(filtered_df["traffic_source"].dropna().unique())
    device_options = sorted(filtered_df["device"].dropna().unique())
    country_options = sorted(filtered_df["country"].dropna().unique())

    selected_events = st.sidebar.multiselect(
        "Event Type",
        event_options,
        default=event_options
    )

    selected_sources = st.sidebar.multiselect(
        "Traffic Source",
        source_options,
        default=source_options
    )

    selected_devices = st.sidebar.multiselect(
        "Device",
        device_options,
        default=device_options
    )

    selected_countries = st.sidebar.multiselect(
        "Country",
        country_options,
        default=country_options
    )

    # Apply filters
    filtered_df = filtered_df[
        filtered_df["event_type"].isin(selected_events) &
        filtered_df["traffic_source"].isin(selected_sources) &
        filtered_df["device"].isin(selected_devices) &
        filtered_df["country"].isin(selected_countries)
    ].copy()

    st.sidebar.divider()
    st.sidebar.caption("Data source: PostgreSQL")
    st.sidebar.caption("Refresh interval: 10 seconds cache")

    # -----------------------------------
    # EMPTY FILTER CHECK
    # -----------------------------------

    if filtered_df.empty:
        st.warning("No records match your selected filters.")
        st.stop()

    # -----------------------------------
    # COMMON KPI CALCULATIONS
    # -----------------------------------

    total_events = len(filtered_df)
    total_users = filtered_df["user_id"].nunique()
    total_sessions = filtered_df["session_id"].nunique()
    total_revenue = filtered_df["revenue"].sum()

    # -----------------------------------
    # PAGE 1: OVERVIEW
    # -----------------------------------

    if page == "🏠 Overview":

        st.header("🏠 Website Performance Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Events", f"{total_events:,}")
        col2.metric("Total Users", f"{total_users:,}")
        col3.metric("Total Sessions", f"{total_sessions:,}")
        col4.metric("Total Revenue", f"₹{total_revenue:,.2f}")

        st.divider()

        left, right = st.columns(2)

        with left:

            st.subheader("Event Type Distribution")

            event_data = (
                filtered_df.groupby("event_type")
                .size()
                .reset_index(name="total_events")
            )

            fig = px.pie(
                event_data,
                names="event_type",
                values="total_events",
                hole=0.5,
                template="plotly_dark"
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(fig, width="stretch")

        with right:

            st.subheader("Traffic Source Distribution")

            source_data = (
                filtered_df.groupby("traffic_source")
                .size()
                .reset_index(name="total_events")
            )

            fig = px.bar(
                source_data,
                x="traffic_source",
                y="total_events",
                template="plotly_dark"
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(fig, width="stretch")

        st.subheader("Daily Website Traffic")

        daily_data = (
            filtered_df.assign(
                event_date=filtered_df["event_timestamp"].dt.date
            )
            .groupby("event_date")
            .size()
            .reset_index(name="total_events")
        )

        fig = px.line(
            daily_data,
            x="event_date",
            y="total_events",
            markers=True,
            template="plotly_dark"
        )

        st.plotly_chart(fig, width="stretch")


    # -----------------------------------
    # PAGE 2: TRAFFIC ANALYSIS
    # -----------------------------------

    elif page == "📈 Traffic Analysis":

        st.header("📈 Website Traffic Analysis")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Traffic by Source")

            source_data = (
                filtered_df.groupby("traffic_source")
                .size()
                .reset_index(name="total_events")
            )

            fig = px.bar(
                source_data,
                x="traffic_source",
                y="total_events",
                color="traffic_source",
                template="plotly_dark"
            )

            st.plotly_chart(fig, width="stretch")

        with col2:

            st.subheader("Page Performance")

            page_data = (
                filtered_df.groupby("page_url")
                .size()
                .reset_index(name="total_events")
                .sort_values("total_events", ascending=False)
            )

            fig = px.bar(
                page_data,
                x="page_url",
                y="total_events",
                template="plotly_dark"
            )

            st.plotly_chart(fig, width="stretch")

        st.subheader("Traffic Event Trend")

        trend_data = (
            filtered_df.assign(
                event_date=filtered_df["event_timestamp"].dt.date
            )
            .groupby(["event_date", "event_type"])
            .size()
            .reset_index(name="total_events")
        )

        fig = px.line(
            trend_data,
            x="event_date",
            y="total_events",
            color="event_type",
            markers=True,
            template="plotly_dark"
        )

        st.plotly_chart(fig, width="stretch")


    # -----------------------------------
    # PAGE 3: AUDIENCE AND DEVICES
    # -----------------------------------

    elif page == "👥 Audience & Devices":

        st.header("👥 Audience & Device Analytics")

        col1, col2, col3 = st.columns(3)

        col1.metric("Unique Users", f"{total_users:,}")
        col2.metric("Sessions", f"{total_sessions:,}")
        col3.metric(
            "Events per User",
            f"{total_events / total_users:.2f}" if total_users else "0"
        )

        left, right = st.columns(2)

        with left:

            st.subheader("Device Distribution")

            device_data = (
                filtered_df.groupby("device")
                .size()
                .reset_index(name="total_events")
            )

            fig = px.pie(
                device_data,
                names="device",
                values="total_events",
                hole=0.45,
                template="plotly_dark"
            )

            st.plotly_chart(fig, width="stretch")

        with right:

            st.subheader("Country-wise Visitors")

            country_data = (
                filtered_df.groupby("country")["user_id"]
                .nunique()
                .reset_index(name="total_users")
                .sort_values("total_users", ascending=False)
            )

            fig = px.bar(
                country_data,
                x="country",
                y="total_users",
                template="plotly_dark"
            )

            st.plotly_chart(fig, width="stretch")


    # -----------------------------------
    # PAGE 4: REVENUE AND EVENTS
    # -----------------------------------

    elif page == "💰 Revenue & Events":

        st.header("💰 Revenue & Event Analytics")

        col1, col2 = st.columns(2)

        col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")

        purchase_count = (
            filtered_df["event_type"] == "purchase"
        ).sum()

        col2.metric("Purchase Events", f"{purchase_count:,}")

        st.divider()

        st.subheader("Revenue by Country")

        revenue_data = (
            filtered_df.groupby("country")["revenue"]
            .sum()
            .reset_index()
            .sort_values("revenue", ascending=False)
        )

        fig = px.bar(
            revenue_data,
            x="country",
            y="revenue",
            color="revenue",
            template="plotly_dark"
        )

        st.plotly_chart(fig, width="stretch")

        st.subheader("Website Event Records")

        st.dataframe(
            filtered_df.sort_values(
                "event_timestamp", ascending=False
            ),
            width="stretch",
            hide_index=True
        )

        csv_data = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Filtered Data CSV",
            data=csv_data,
            file_name="website_traffic_report.csv",
            mime="text/csv"
        )

    # -----------------------------------
    # FOOTER
    # -----------------------------------

    st.divider()

    st.caption(
        "Real-Time Website Traffic Analytics | "
        "Python • PostgreSQL • Streamlit • Plotly"
    )

except Exception as error:

    st.error("Dashboard loading failed.")
    st.exception(error)
