import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

def run():

    st.header("💰 BNPL Default Risk Prediction")

    uploaded_file = st.file_uploader("Upload BNPL Dataset CSV", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        if "default" not in df.columns:
            st.error("Dataset must contain 'default' column")
            return

        X = df.drop("default", axis=1)
        y = df["default"]

        X = pd.get_dummies(X)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42
        )

        model = LogisticRegression(max_iter=1000)
        model.fit(X_train, y_train)

        accuracy = model.score(X_test, y_test)

        st.metric("Model Accuracy", round(accuracy * 100, 2))
