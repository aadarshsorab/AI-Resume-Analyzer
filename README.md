
# AI-Powered Resume Analyzer & Job Matcher

## Project Overview

The AI-Powered Resume Analyzer is a web application developed using Python and Flask. It analyzes PDF resumes and compares them with job descriptions to identify matching skills, missing skills, and estimated resume match scores.

The application also provides personalized skill improvement suggestions and stores previous analysis results in a MySQL database.

## Features

- Upload resumes in PDF format.
- Extract text from PDF resumes.
- Clean and preprocess resume and job description text.
- Identify technical skills using a predefined skill dictionary.
- Compare resume skills with job requirements.
- Calculate skill coverage using skill matching.
- Calculate text similarity using TF-IDF and cosine similarity.
- Generate an estimated overall match score.
- Identify matched and missing skills.
- Provide personalized skill improvement suggestions.
- Store analysis results in MySQL.
- View previous analyses through a dashboard.
- Display dashboard statistics.
- View individual analysis details.
- Delete previous analysis records.
- Automated unit testing.

## Technologies Used

**Programming Language:** Python

**Backend:** Flask

**Frontend:** HTML, CSS

**Database:** MySQL

**PDF Processing:** PyMuPDF

**Text Processing:** Python Regular Expressions

**Machine Learning:** Scikit-learn (TF-IDF and Cosine Similarity)

**Data Handling:** Pandas

**Version Control:** Git and GitHub

## Project Workflow

1. User uploads a PDF resume.
2. The application extracts text from the PDF.
3. Resume and job description text are cleaned.
4. Technical skills are identified.
5. Resume skills are compared with job requirements.
6. Skill coverage and text similarity are calculated.
7. An estimated overall match score is generated.
8. Matched skills, missing skills, and improvement suggestions are displayed.
9. Analysis results are stored in MySQL.
10. Users can view previous analyses through the dashboard.

## Match Score Calculation

The application uses the following formula:

Final Match Score = (Skill Coverage × 0.70) + (Text Similarity × 0.30)

The score is an estimated measure based on the application's matching logic. It is not an official ATS score or a guarantee of job selection.

## Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── modules/
│   ├── resume_parser.py
│   ├── text_preprocessing.py
│   ├── skill_extractor.py
│   ├── resume_matcher.py
│   └── skill_recommender.py
│
├── database/
│   └── db.py
│
├── templates/
│   ├── index.html
│   ├── upload.html
│   ├── result.html
│   ├── dashboard.html
│   └── analysis_details.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   └── images/
│
├── uploads/
│
└── tests/
    ├── test_parser.py
    ├── test_skills.py
    ├── test_matcher.py
    ├── test_database.py
    └── test_core.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Resume-Analyzer
```

### 2. Create a virtual environment

```bash
py -3.13 -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure MySQL

Create a database named:

```sql
CREATE DATABASE resume_analyzer;
```

Create the `analysis_history` table using the database schema in the project setup instructions.

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=resume_app
DB_PASSWORD=YOUR_MYSQL_PASSWORD
DB_NAME=resume_analyzer
```

Replace the password with your own MySQL application-user password.

### 7. Run the application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000/

## Run Automated Tests

Execute:

```bash
python -m unittest tests.test_core -v
```

## Future Enhancements

- Improved skill extraction and synonym recognition.
- Support for additional resume formats.
- Resume analysis charts and visual reports.
- More advanced job recommendation features.
- Cloud deployment.

## Author

MCA Graduate | Python Developer | DevOps Enthusiast
