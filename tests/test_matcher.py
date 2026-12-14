import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modules.resume_matcher import match_resume

resume_text = """
MCA graduate with knowledge of Python, Java, Flask,
MySQL, HTML, CSS, Docker, Jenkins and Kubernetes.
Experience in developing web applications.
"""

job_description = """
We are looking for a Python Developer.

Required Skills:
Python, Flask, MySQL, HTML, CSS, JavaScript,
Git, Docker and AWS.

Responsibilities:
Develop and maintain web applications.
"""

result = match_resume(resume_text, job_description)

print("Resume Skills:", result["resume_skills"])
print("Job Skills:", result["job_skills"])
print("Matched Skills:", result["matched_skills"])
print("Missing Skills:", result["missing_skills"])
print("Skill Score:", result["skill_score"], "%")
print("Text Similarity:", result["text_score"], "%")
print("Final Match Score:", result["final_score"], "%")
