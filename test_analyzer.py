from resume_parser import extract_resume_text
from job_parser import extract_job_skills
from skill_extractor import extract_skills
from matcher import match_skills
from utils.preprocess import preprocess_text
from recommender import recommend_skills


resume_path = "resumes/sample_resume.pdf"

job_description = """
ml engineer
"""


# Resume pipeline
resume_text = extract_resume_text(resume_path)
resume_tokens = preprocess_text(resume_text)
resume_skills = extract_skills(resume_tokens)

# Job pipeline
job_skills = extract_job_skills(job_description)

# Matching
matched, missing, score = match_skills(resume_skills, job_skills)

#Recommendations
recommendations = recommend_skills(missing)


print("\nRESUME SKILLS")
print(resume_skills)

print("\nJOB SKILLS")
print(job_skills)


print("\nMATCHED SKILLS")
print(matched)

print("\nMISSING SKILLS")
print(missing)

print("\nRECOMMENDED SKILLS TO LEARN")

for r in recommendations:
    print("-", r)

print("\nMATCH SCORE")
print(round(score,2), "%")

