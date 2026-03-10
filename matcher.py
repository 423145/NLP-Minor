from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load transformer only once
model = SentenceTransformer("all-MiniLM-L6-v2")


def match_skills(resume_skills, job_skills):

    if len(resume_skills) == 0 or len(job_skills) == 0:
        return [], job_skills, 0


    resume_embeddings = model.encode(resume_skills)

    job_embeddings = model.encode(job_skills)


    similarity_matrix = cosine_similarity(resume_embeddings, job_embeddings)


    matched = []
    missing = []

    threshold = 0.6


    for j, job_skill in enumerate(job_skills):

        scores = similarity_matrix[:, j]

        if max(scores) >= threshold:
            matched.append(job_skill)
        else:
            missing.append(job_skill)


    score = (len(matched) / len(job_skills)) * 100


    return matched, missing, score