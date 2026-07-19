import streamlit as st
from pypdf import PdfReader
from utils.pdf_reader import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.resume_scorer import calculate_score
from utils.job_recommender import recommend_jobs

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄"
)


st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume PDF and analyze your skills."
)


uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf"]
)


if uploaded_file:

    resume_text = extract_text_from_pdf(uploaded_file)
    skills = extract_skills(resume_text)
    score = calculate_score(resume_text,skills)
    jobs = recommend_jobs(skills)
        

    st.subheader("Detected Skills")

    for skill in skills:
        st.success(skill)
    
    st.subheader("Resume Score")

    st.progress(score / 100)

    st.success(
        f"Your Resume Score: {score}/100"
    )
    
    recommended_jobs = recommend_jobs(skills)

    st.subheader("Recommended Jobs")

    for job in recommended_jobs:
        st.info(job)
    

    st.subheader("Resume Content")

    st.text_area(
        "Extracted Text",
        resume_text,
        height=400
    )
    
   
