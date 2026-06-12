import streamlit as st
from utils.prediction import predict_grade

st.title("🎯 Student Grade Prediction")

age = st.slider("Age", 15, 18, 16)

gender = st.selectbox(
    "Gender",
    [0, 1]
)

ethnicity = st.selectbox(
    "Ethnicity",
    [0, 1, 2, 3]
)

parent_edu = st.selectbox(
    "Parental Education",
    [0, 1, 2, 3, 4]
)

study_time = st.slider(
    "Study Time Weekly",
    0.0,
    20.0,
    5.0
)

absences = st.slider(
    "Absences",
    0,
    30,
    5
)

tutoring = st.selectbox(
    "Tutoring",
    [0, 1]
)

parent_support = st.selectbox(
    "Parental Support",
    [0, 1, 2, 3, 4]
)

extra = st.selectbox(
    "Extracurricular",
    [0, 1]
)

sports = st.selectbox(
    "Sports",
    [0, 1]
)

music = st.selectbox(
    "Music",
    [0, 1]
)

volunteer = st.selectbox(
    "Volunteering",
    [0, 1]
)

gpa = st.slider(
    "GPA",
    0.0,
    4.0,
    2.5
)

if st.button("Predict Grade"):

    prediction, confidence = predict_grade([
        age,
        gender,
        ethnicity,
        parent_edu,
        study_time,
        absences,
        tutoring,
        parent_support,
        extra,
        sports,
        music,
        volunteer,
        gpa
    ])

    st.success(
        f"Predicted Grade Class: {prediction}"
    )

    st.progress(float(confidence))

    st.write(
        f"Confidence: {confidence*100:.2f}%"
    )