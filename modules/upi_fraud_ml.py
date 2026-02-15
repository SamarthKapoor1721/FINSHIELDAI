import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns

def run():

    st.header("🤖 UPI Fraud Detection (ML Model)")

    uploaded_file = st.file_uploader("Upload Labeled Fraud Dataset CSV", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        if "is_fraud" not in df.columns:
            st.error("Dataset must contain 'is_fraud' column")
            return

        # Show fraud distribution
        st.subheader("Fraud Distribution")
        st.bar_chart(df["is_fraud"].value_counts())

        X = df.drop("is_fraud", axis=1)
        y = df["is_fraud"]

        X = pd.get_dummies(X)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42
        )

        model = RandomForestClassifier(
            n_estimators=200,
            class_weight="balanced",
            random_state=42
        )

        model.fit(X_train, y_train)

        accuracy = model.score(X_test, y_test)

        st.metric("Model Accuracy", f"{round(accuracy * 100, 2)}%")

        predictions = model.predict(X_test)

        st.subheader("Classification Report")
        st.text(classification_report(y_test, predictions))

        # Confusion Matrix
        st.subheader("Confusion Matrix")

        cm = confusion_matrix(y_test, predictions)

        fig, ax = plt.subplots()
        sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=ax)
        st.pyplot(fig)

        # Feature Importance
        st.subheader("Feature Importance")

        importances = pd.Series(
            model.feature_importances_,
            index=X.columns
        ).sort_values(ascending=False)

        st.bar_chart(importances.head(10))
