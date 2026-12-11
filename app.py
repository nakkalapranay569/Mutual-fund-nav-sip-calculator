import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from sip_calculator import calculate_sip

st.set_page_config(
    page_title="Mutual Fund NAV & SIP Calculator",
    page_icon="📈",
    layout="wide"
)

DATA_FILE = Path(__file__).parent / "data" / "nav_data.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE, parse_dates=["date"])

df = load_data()
st.title("📈 Mutual Fund NAV and SIP Calculator")
st.write("Python Hackathon Project | Batch B-19")
st.markdown("---")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Mutual Fund NAV", "SIP Calculator", "About Project"]
)

if menu == "Dashboard":

    st.header("Project Dashboard")

    col1, col2, col3 = st.columns(3)

    latest = df.sort_values("date").groupby("scheme").tail(1)

    col1.metric("Total Funds", df["scheme"].nunique())
    col2.metric("NAV Records", len(df))
    col3.metric("Average NAV", f"₹{latest['nav'].mean():.2f}")

    st.subheader("Latest Mutual Fund NAV")
    st.dataframe(latest, use_container_width=True)

    fig = px.line(
        df,
        x="date",
        y="nav",
        color="scheme",
        markers=True,
        title="Mutual Fund NAV Trends"
    )

    st.plotly_chart(fig, use_container_width=True)

elif menu == "Mutual Fund NAV":

    st.header("Mutual Fund NAV Details")

    schemes = sorted(df["scheme"].unique())

    selected = st.selectbox("Select Fund", schemes)

    fund = df[df["scheme"] == selected].sort_values("date")

    st.metric("Latest Sample NAV", f"₹{fund.iloc[-1]['nav']:.2f}")

    fig = px.line(
        fund,
        x="date",
        y="nav",
        markers=True,
        title=selected
    )

    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(fund, use_container_width=True)

elif menu == "SIP Calculator":

    st.header("SIP Calculator")

    amount = st.number_input(
        "Monthly Investment (₹)",
        min_value=100,
        value=2000,
        step=500
    )

    rate = st.number_input(
        "Expected Annual Return (%)",
        min_value=0.0,
        max_value=30.0,
        value=12.0
    )

    years = st.number_input(
        "Investment Period (Years)",
        min_value=1,
        max_value=50,
        value=5
    )

    if st.button("Calculate SIP"):

        result = calculate_sip(amount, rate, years)

        st.subheader("Investment Results")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Investment",
            f"₹{result['invested']:,.2f}"
        )

        c2.metric(
            "Estimated Value",
            f"₹{result['future_value']:,.2f}"
        )

        c3.metric(
            "Estimated Profit",
            f"₹{result['gain']:,.2f}"
        )

        chart = pd.DataFrame({
            "Category": ["Investment", "Estimated Profit"],
            "Amount": [
                result["invested"],
                result["gain"]
            ]
        })

        fig = px.pie(
            chart,
            names="Category",
            values="Amount",
            hole=0.4
        )

        st.plotly_chart(fig)

        st.info("This is an estimated return, not a guaranteed return.")
elif menu == "About Project":

    st.header("About Our Project")

    st.write("""
    Mutual Fund NAV and SIP Calculator is a Python-based
    application designed to help users understand mutual
    fund NAV values and calculate estimated SIP returns.

    Features:
    - Mutual Fund NAV tracking using sample data
    - SIP investment calculation
    - Investment profit estimation
    - Graphical representation
    - Simple and user-friendly interface
    """)

    st.subheader("Technologies Used")
    st.write("Python, Streamlit, Pandas and Plotly")