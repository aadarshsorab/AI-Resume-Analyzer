
import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from modules.text_preprocessing import clean_text
from modules.skill_extractor import extract_skills
from modules.resume_matcher import match_resume


class TestResumeAnalyzer(unittest.TestCase):

    def test_text_preprocessing(self):

        text = "PYTHON Developer! Skills: Java."

        result = clean_text(text)

        self.assertEqual(
            result,
            "python developer skills java"
        )

    def test_skill_extraction(self):

        text = "I know Python, Java, Flask and Docker."

        skills = extract_skills(text)

        self.assertIn("python", skills)
        self.assertIn("java", skills)
        self.assertIn("flask", skills)
        self.assertIn("docker", skills)

    def test_java_and_javascript_detection(self):

        text = "I know Java and JavaScript."

        skills = extract_skills(text)

        self.assertIn("java", skills)
        self.assertIn("javascript", skills)

    def test_resume_matching(self):

        resume = "Python Flask HTML CSS"
        job = "Python Flask MySQL Git"

        result = match_resume(resume, job)

        self.assertIn("python", result["matched_skills"])
        self.assertIn("flask", result["matched_skills"])

        self.assertIn("mysql", result["missing_skills"])
        self.assertIn("git", result["missing_skills"])

        self.assertEqual(result["skill_score"], 50.0)

    def test_match_score_range(self):

        resume = "Python Flask Docker"
        job = "Python Flask MySQL"

        result = match_resume(resume, job)

        self.assertGreaterEqual(result["final_score"], 0)
        self.assertLessEqual(result["final_score"], 100)


if __name__ == "__main__":
    unittest.main()
