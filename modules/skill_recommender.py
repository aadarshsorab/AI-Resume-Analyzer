
SKILL_SUGGESTIONS = {
    "mysql": "Learn MySQL database creation, tables, queries, joins and CRUD operations.",

    "machine learning": "Study supervised learning, unsupervised learning and basic machine learning algorithms.",

    "scikit-learn": "Practice machine learning using Scikit-learn, including classification and model evaluation.",

    "pandas": "Learn Pandas for data cleaning, data manipulation and working with DataFrames.",

    "javascript": "Practice JavaScript fundamentals, functions, arrays and DOM manipulation.",

    "aws": "Learn AWS fundamentals, including EC2, S3, IAM and cloud deployment.",

    "rest api": "Learn how REST APIs work and practice creating APIs using Flask."
}


def generate_suggestions(missing_skills):

    suggestions = []

    for skill in missing_skills:

        suggestion = SKILL_SUGGESTIONS.get(
            skill,
            f"Learn the fundamentals of {skill} and practise with a small project."
        )

        suggestions.append({
            "skill": skill,
            "suggestion": suggestion
        })

    return suggestions
