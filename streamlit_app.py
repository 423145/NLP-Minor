import streamlit as st
import os

from resume_parser import extract_resume_text
from utils.preprocess import preprocess_text
from skill_extractor import extract_skills
from job_parser import extract_job_skills
from matcher import match_skills
from recommender import recommend_skills


st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("AI Resume Analyzer & Candidate Ranking")

st.write("Upload resumes and analyze candidate-job skill matching.")


uploaded_files = st.file_uploader(
    "Upload Resume PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

job_description = st.text_area(
    "Enter Job Description",
    height=200
)


if st.button("Analyze Candidates"):

    if not uploaded_files:
        st.warning("Please upload at least one resume.")
        st.stop()

    if job_description.strip() == "":
        st.warning("Please enter a job description.")
        st.stop()


    # Extract job skills
    job_skills = extract_job_skills(job_description)

    st.subheader("Extracted Job Skills")

    if job_skills:
        for skill in job_skills:
            st.write("•", skill)
    else:
        st.write("No skills detected from job description.")


    results = []


    for file in uploaded_files:

        temp_path = f"temp_{file.name}"

        with open(temp_path, "wb") as f:
            f.write(file.getbuffer())


        resume_text = extract_resume_text(temp_path)

        tokens = preprocess_text(resume_text)

        resume_skills = extract_skills(tokens)

        matched, missing, score = match_skills(resume_skills, job_skills)

        recommendations = recommend_skills(missing)

        results.append({
            "name": file.name,
            "score": score,
            "matched": matched,
            "missing": missing,
            "recommendations": recommendations
        })

        os.remove(temp_path)


    # Ranking
    results = sorted(results, key=lambda x: x["score"], reverse=True)


    st.subheader("Candidate Ranking")


    for i, r in enumerate(results):

        st.markdown(f"### Rank {i+1}: {r['name']}")

        st.progress(r["score"] / 100)

        st.write(f"Match Score: **{round(r['score'],2)} %**")

        col1, col2 = st.columns(2)


        with col1:

            st.write("Matched Skills")

            if r["matched"]:
                for s in r["matched"]:
                    st.success(s)
            else:
                st.write("None")


        with col2:

            st.write("Missing Skills")

            if r["missing"]:
                for s in r["missing"]:
                    st.error(s)
            else:
                st.write("None")


        st.write("Recommended Skills")

        if r["recommendations"]:
            for rec in r["recommendations"]:
                st.info(rec)
        else:
            st.write("No recommendations")


        st.divider()