import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Analytics")

df = pd.read_csv(
    "Student_performance_data_.csv"
)

# Grade Distribution

fig1 = px.histogram(
    df,
    x="GradeClass",
    color="GradeClass",
    title="Grade Distribution"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# GPA Distribution

fig2 = px.histogram(
    df,
    x="GPA",
    title="GPA Distribution"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# Study Time vs GPA

fig3 = px.scatter(
    df,
    x="StudyTimeWeekly",
    y="GPA",
    color="GradeClass",
    title="Study Time vs GPA"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# Correlation

corr = df.corr(numeric_only=True)

fig4 = px.imshow(
    corr,
    text_auto=True,
    title="Correlation Heatmap"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)