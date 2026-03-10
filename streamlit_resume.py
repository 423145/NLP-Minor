import streamlit as st

from resume_parser import extract_resume_text
from utils.preprocess import preprocess_text
from skill_extractor import extract_skills
from job_parser import extract_job_skills
from matcher import match_skills
from recommender import recommend_skills


st.set_page_config(page_title="NLP Resume Analyzer", layout="wide")

st.title("AI Resume Analyzer & Job Skill Matcher")

st.write("Upload a resume and provide a job description to analyze skill match.")

# Upload resume
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# Job description
job_description = st.text_area(
    "Enter Job Description",
    height=200
)

if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload a resume.")
        st.stop()

    if job_description.strip() == "":
        st.warning("Please enter a job description.")
        st.stop()

    # Save uploaded resume temporarily
    with open("temp_resume.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Resume pipeline
    resume_text = extract_resume_text("temp_resume.pdf")
    resume_tokens = preprocess_text(resume_text)
    resume_skills = extract_skills(resume_tokens)

    # Job pipeline
    job_skills = extract_job_skills(job_description)

    # Matching
    matched, missing, score = match_skills(resume_skills, job_skills)

    recommendations = recommend_skills(missing)

    # Display results
    st.subheader("Match Score")

    st.progress(score / 100)

    st.metric("Resume Match", f"{round(score,2)} %")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Resume Skills")

        if resume_skills:
            for skill in resume_skills:
                st.write("•", skill)
        else:
            st.write("No skills detected")

    with col2:

        st.subheader("Job Skills")

        if job_skills:
            for skill in job_skills:
                st.write("•", skill)
        else:
            st.write("No skills detected")

    st.divider()

    col3, col4 = st.columns(2)

    with col3:

        st.subheader("Matched Skills")

        if matched:
            for skill in matched:
                st.success(skill)
        else:
            st.write("No matched skills")

    with col4:

        st.subheader("Missing Skills")

        if missing:
            for skill in missing:
                st.error(skill)
        else:
            st.write("No missing skills")

    st.divider()

    st.subheader("Recommended Skills to Learn")

    if recommendations:
        for rec in recommendations:
            st.info(rec)
    else:
        st.write("No recommendations needed. Good match!")