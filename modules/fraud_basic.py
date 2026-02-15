import streamlit as st
import pandas as pd
import numpy as np

def run():

    st.header("💳 Transaction Fraud Flagging System")

    uploaded_file = st.file_uploader("Upload Transaction CSV", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        required_cols = {"transaction_id", "amount", "transaction_type", "location"}
        if not required_cols.issubset(df.columns):
            st.error("CSV must contain: transaction_id, amount, transaction_type, location")
            return

        st.subheader("Raw Data")
        st.dataframe(df.head())

        # Rule-based fraud detection
        df["high_amount_flag"] = df["amount"] > 50000
        df["international_flag"] = df["location"] != "India"

        df["fraud_flag"] = df["high_amount_flag"] | df["international_flag"]

        col1, col2 = st.columns(2)
        col1.metric("Total Transactions", len(df))
        col2.metric("Fraudulent Transactions", df["fraud_flag"].sum())

        st.subheader("Flagged Transactions")
        st.dataframe(df[df["fraud_flag"]])
