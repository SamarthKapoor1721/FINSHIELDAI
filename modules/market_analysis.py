import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt
from datetime import date, timedelta


def run():

    st.header("📈 Market Price Analysis")

    ticker = st.text_input("Enter Stock Ticker (Example: AAPL)", "AAPL")

    # Period selection including an option for a custom date range
    period_choice = st.selectbox(
        "Select period",
        [
            "1 Month",
            "3 Months",
            "6 Months",
            "1 Year",
            "5 Years",
            "Max",
            "Custom Range",
        ],
        index=3,
    )

    start_date = None
    end_date = None
    if period_choice == "Custom Range":
        today = date.today()
        default_start = today - timedelta(days=365)
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("Start date", default_start)
        with col2:
            end_date = st.date_input("End date", today)

    if st.button("Fetch Data"):
        # Map friendly labels to yfinance period or use start/end when custom
        period_map = {
            "1 Month": "1mo",
            "3 Months": "3mo",
            "6 Months": "6mo",
            "1 Year": "1y",
            "5 Years": "5y",
            "Max": "max",
        }

        try:
            if period_choice == "Custom Range":
                if start_date is None or end_date is None:
                    st.error("Please select both start and end dates for a custom range.")
                    return
                if start_date >= end_date:
                    st.error("Start date must be earlier than end date.")
                    return

                data = yf.download(ticker, start=start_date.isoformat(), end=end_date.isoformat())
            else:
                period = period_map.get(period_choice, "1y")
                data = yf.download(ticker, period=period)
        except Exception as e:
            st.error(f"Error fetching data: {e}")
            return

        if data is None or data.empty:
            st.error("No data found for this ticker/period. Please check the ticker or the date range.")
            return

        st.subheader("Price Data (sample)")
        st.dataframe(data.tail())

        st.subheader("Closing Price Trend")

        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(data.index, data["Close"], color="#38bdf8")
        title_period = (
            f"{start_date} to {end_date}" if period_choice == "Custom Range" else period_choice
        )
        ax.set_title(f"{ticker} Closing Price ({title_period})")
        ax.set_xlabel("Date")
        ax.set_ylabel("Close")
        ax.grid(alpha=0.2)
        st.pyplot(fig)
