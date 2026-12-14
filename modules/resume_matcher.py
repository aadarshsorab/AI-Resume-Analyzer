
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from modules.text_preprocessing import clean_text
from modules.skill_extractor import extract_skills


def match_resume(resume_text, job_description):

    # Clean both texts
    cleaned_resume = clean_text(resume_text)
    cleaned_job = clean_text(job_description)

    # Extract skills
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    # Find matched and missing skills
    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Calculate skill coverage
    if len(job_skills) > 0:
        skill_score = (
            len(matched_skills) / len(job_skills)
        ) * 100
    else:
        skill_score = 0

    # Calculate text similarity
    if cleaned_resume.strip() and cleaned_job.strip():
        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform([
            cleaned_resume,
            cleaned_job
        ])

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        text_score = similarity * 100
    else:
        text_score = 0

    # Calculate final match score
    final_score = (skill_score * 0.7) + (text_score * 0.3)

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_score": round(skill_score, 2),
        "text_score": round(text_score, 2),
        "final_score": round(final_score, 2)
    }
