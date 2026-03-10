import json


synonyms = {

    "frontend": "react",
    "front-end": "react",

    "backend": "nodejs",

    "ai": "artificial intelligence",

    "ml": "machine learning",

    "dl": "deep learning"
}


def load_skills():
    with open("skills_db.json") as f:
        return json.load(f)["skills"]


def extract_skills(tokens):

    skills_db = load_skills()

    tokens = [t.lower() for t in tokens]

    # replace synonyms
    tokens = [synonyms.get(t, t) for t in tokens]

    found_skills = []

    token_set = set(tokens)

    for skill in skills_db:

        skill_tokens = skill.split()

        if set(skill_tokens).issubset(token_set):
            found_skills.append(skill)

    return list(set(found_skills))