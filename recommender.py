def recommend_skills(missing_skills):

    recommendations = []

    categories = {

        "programming": [
            "python","java","c","c++","javascript"
        ],

        "web": [
            "html","css","javascript","react","nodejs","expressjs"
        ],

        "database": [
            "sql","mysql","postgresql","mongodb"
        ],

        "devops": [
            "docker","kubernetes","aws","linux"
        ],

        "ml_ai": [
            "machine learning","deep learning","nlp","tensorflow","pytorch"
        ],

        "data": [
            "pandas","numpy","scikit-learn"
        ]
    }


    for skill in missing_skills:

        if skill in categories["programming"]:
            recommendations.append(
                f"Improve your programming proficiency in {skill} by solving problems on LeetCode or building small projects."
            )

        elif skill in categories["web"]:
            recommendations.append(
                f"Build web applications using {skill} and deploy a full-stack project."
            )

        elif skill in categories["database"]:
            recommendations.append(
                f"Practice database design and queries using {skill}."
            )

        elif skill in categories["devops"]:
            recommendations.append(
                f"Learn deployment and infrastructure concepts using {skill}."
            )

        elif skill in categories["ml_ai"]:
            recommendations.append(
                f"Study AI concepts and build models using {skill}."
            )

        elif skill in categories["data"]:
            recommendations.append(
                f"Practice data analysis using {skill} with real datasets."
            )

        else:
            recommendations.append(
                f"Consider learning {skill} through projects and online courses."
            )

    return recommendations