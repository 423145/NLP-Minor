import json
from utils.preprocess import preprocess_text
from skill_extractor import extract_skills


def load_role_categories():
    with open("role_categories.json") as f:
        return json.load(f)


def load_category_skills():
    with open("category_skills.json") as f:
        return json.load(f)


def extract_job_skills(job_text):

    # Extract skills normally
    tokens = preprocess_text(job_text)
    skills = extract_skills(tokens)

    role_map = load_role_categories()
    category_map = load_category_skills()

    text = job_text.lower()

    # Detect role
    for role, category in role_map.items():

        if role in text:

            for s in category_map.get(category, []):
                if s not in skills:
                    skills.append(s)

    return list(set(skills))