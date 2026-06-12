import streamlit as st
import pandas as pd

st.title("📊 Dashboard")

df = pd.read_csv(
    "Student_performance_data_.csv"
)

st.dataframe(df)

st.metric(
    "Students",
    len(df)
)

st.metric(
    "Features",
    len(df.columns)
)

st.subheader("Statistics")

st.dataframe(
    df.describe()
)