import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def run():

    st.header("🏦 AEPS Rural Financial Inclusion Dashboard")

    uploaded_file = st.file_uploader("Upload AEPS Data CSV", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        required_cols = {"district", "transactions"}
        if not required_cols.issubset(df.columns):
            st.error("CSV must contain district and transactions")
            return

        st.subheader("Transactions by District")

        fig, ax = plt.subplots()
        df.groupby("district")["transactions"].sum().plot(kind="bar", ax=ax)
        st.pyplot(fig)

        st.metric("Total Transactions", df["transactions"].sum())
