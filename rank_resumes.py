import os

from resume_parser import extract_resume_text
from utils.preprocess import preprocess_text
from skill_extractor import extract_skills
from job_parser import extract_job_skills
from matcher import match_skills


resume_folder = "resumes"


job_description = """
Looking for a Machine Learning Engineer with skills in
Python, Machine Learning, SQL, TensorFlow, and Docker.
"""


job_skills = extract_job_skills(job_description)

results = []


for file in os.listdir(resume_folder):

    if file.endswith(".pdf"):

        path = os.path.join(resume_folder, file)

        text = extract_resume_text(path)

        tokens = preprocess_text(text)

        resume_skills = extract_skills(tokens)

        matched, missing, score = match_skills(resume_skills, job_skills)

        results.append((file, score))


# Sort by score
results.sort(key=lambda x: x[1], reverse=True)


print("\nResume Ranking\n")

for rank, (resume, score) in enumerate(results, start=1):

    print(f"{rank}. {resume} → {round(score,2)}%")