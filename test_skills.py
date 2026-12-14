
from modules.skill_extractor import extract_skills

sample_text = """
I have knowledge of Python, Java, Flask, MySQL,
Docker, Jenkins, Kubernetes, HTML, CSS and TensorFlow.
"""

skills = extract_skills(sample_text)

print("Extracted Skills:")
print(skills)
