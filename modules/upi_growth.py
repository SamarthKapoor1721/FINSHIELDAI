import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

def run():

    st.header("📊 UPI Growth Forecast")

    uploaded_file = st.file_uploader("Upload UPI Monthly Data CSV", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        if "transactions" not in df.columns:
            st.error("CSV must contain column: transactions")
            return

        df["month_index"] = np.arange(len(df))

        model = LinearRegression()
        model.fit(df[["month_index"]], df["transactions"])

        future_months = st.slider("Months to Forecast", 1, 12, 6)

        future_index = np.arange(len(df), len(df) + future_months).reshape(-1, 1)
        predictions = model.predict(future_index)

        st.subheader("Forecast Plot")

        fig, ax = plt.subplots()
        ax.plot(df["transactions"], label="Historical")
        ax.plot(range(len(df), len(df) + future_months), predictions, label="Forecast")
        ax.legend()
        st.pyplot(fig)
