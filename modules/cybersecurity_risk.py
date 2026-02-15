import streamlit as st
import pandas as pd

def run():

    st.header("🔐 Cybersecurity Risk Scoring")

    uploaded_file = st.file_uploader("Upload Cyber Risk Dataset CSV", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        required_cols = {"system_id", "failed_logins", "malware_alerts"}
        if not required_cols.issubset(df.columns):
            st.error("CSV must contain system_id, failed_logins, malware_alerts")
            return

        df["risk_score"] = (
            df["failed_logins"] * 2 +
            df["malware_alerts"] * 5
        )

        st.subheader("Risk Scoring Table")
        st.dataframe(df)

        high_risk = df[df["risk_score"] > 20]
        st.metric("High Risk Systems", len(high_risk))
