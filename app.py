
import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

from modules.resume_parser import extract_resume_text
from modules.resume_matcher import match_resume
from modules.skill_recommender import generate_suggestions
from database.db import (
    save_analysis,
    get_analysis_history,
    get_dashboard_stats,
    get_analysis_by_id,
    delete_analysis
)


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload")
def upload():
    return render_template("upload.html")



@app.route("/dashboard")
def dashboard():

    try:
        records = get_analysis_history()
        stats = get_dashboard_stats()

        return render_template(
            "dashboard.html",
            records=records,
            stats=stats
        )

    except Exception as error:
        print("Dashboard error:", error)
        return "Could not load dashboard. Check the terminal."

    

@app.route("/analysis/<int:analysis_id>")
def analysis_details(analysis_id):

    try:
        record = get_analysis_by_id(analysis_id)

        if record is None:
            return "Analysis record not found.", 404

        return render_template(
            "analysis_details.html",
            record=record
        )

    except Exception as error:
        print("Analysis details error:", error)
        return "Could not load analysis details."



@app.route("/delete-analysis/<int:analysis_id>", methods=["POST"])
def delete_analysis_record(analysis_id):

    try:
        deleted = delete_analysis(analysis_id)

        if not deleted:
            return "Analysis record not found.", 404

        return redirect(url_for("dashboard"))

    except Exception as error:
        print("Delete analysis error:", error)
        return "Could not delete analysis. Check the terminal."

@app.route("/analyze", methods=["POST"])
def analyze():

    if "resume" not in request.files:
        return "No resume uploaded."

    file = request.files["resume"]
    job_description = request.form.get("job_description", "").strip()

    if file.filename == "":
        return "Please select a PDF resume."

    if not allowed_file(file.filename):
        return "Only PDF files are allowed."

    if not job_description:
        return "Please enter a job description."

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(filepath)

    try:
        resume_text = extract_resume_text(filepath)
    except Exception as error:
        return f"Could not read the PDF: {error}"

    # Perform resume and job description matching
    result = match_resume(resume_text, job_description)
    suggestions = generate_suggestions(result["missing_skills"])
    # Save analysis results in MySQL
    try:
        analysis_id = save_analysis(filename, job_description, result)
        save_status = f"Analysis saved successfully! Record ID: {analysis_id}"
    
    except Exception as error:
        print("Database save failed:", error)
        save_status = "Analysis completed, but database saving failed. Check the terminal."

    

    return render_template(
        "result.html",
        resume_text=resume_text,
        job_description=job_description,
        result=result,
        suggestions=suggestions,
        save_status=save_status
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
