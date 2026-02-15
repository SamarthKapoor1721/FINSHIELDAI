import streamlit as st
import pandas as pd

def run():

    st.header("🚨 AML Compliance Checker")

    uploaded_file = st.file_uploader("Upload AML Transactions CSV", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        required_cols = {"sender_id", "receiver_id", "amount", "country"}
        if not required_cols.issubset(df.columns):
            st.error("CSV must contain sender_id, receiver_id, amount, country")
            return

        df["high_amount_flag"] = df["amount"] > 200000
        df["foreign_flag"] = df["country"] != "India"

        receiver_counts = df["receiver_id"].value_counts()
        df["repeat_flag"] = df["receiver_id"].map(receiver_counts) > 3

        df["suspicious"] = (
            df["high_amount_flag"] |
            df["foreign_flag"] |
            df["repeat_flag"]
        )

        col1, col2 = st.columns(2)
        col1.metric("Total Transactions", len(df))
        col2.metric("Suspicious Transactions", df["suspicious"].sum())

        st.subheader("Suspicious Transactions")
        st.dataframe(df[df["suspicious"]])
