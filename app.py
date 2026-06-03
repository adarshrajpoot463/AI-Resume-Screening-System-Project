import streamlit as st

from resume_parser import extract_text
from matcher import calculate_match

st.title("AI Resume Screening System")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description"
)

if uploaded_file and job_description:

    resume_text = extract_text(uploaded_file)

    score = calculate_match(
        resume_text,
        job_description
    )

    st.success(
        f"Resume Match Score: {score}%"
    )

    st.subheader("Resume Preview")

    st.write(
        resume_text[:1500]
    )