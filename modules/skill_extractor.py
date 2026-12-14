
import re

SKILL_LIST = [
    "python",
    "java",
    "c",
    "c++",
    "html",
    "css",
    "javascript",
    "bootstrap",
    "sql",
    "mysql",
    "flask",
    "django",
    "machine learning",
    "deep learning",
    "tensorflow",
    "keras",
    "scikit-learn",
    "pandas",
    "numpy",
    "cnn",
    "vgg16",
    "vgg19",
    "mobilenet",
    "linux",
    "git",
    "github",
    "docker",
    "jenkins",
    "kubernetes",
    "minikube",
    "aws",
    "rest api",
    "mongodb",
    "data analysis",
    "communication",
    "problem solving"
]


def extract_skills(text):

    text = text.lower()
    found_skills = []

    for skill in SKILL_LIST:

        pattern = r'(?<![a-z0-9])' + re.escape(skill) + r'(?![a-z0-9])'

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills
