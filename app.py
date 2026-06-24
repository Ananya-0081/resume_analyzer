from flask import Flask, render_template, request
from utils.pdf_extractor import extract_text_from_pdf
from utils.skill_extractor import extract_skills
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    resume = request.files["resume"]

    filepath = os.path.join(
        UPLOAD_FOLDER,
        resume.filename
    )

    resume.save(filepath)

    resume_text = extract_text_from_pdf(filepath)
    detected_skills = extract_skills(resume_text)

    return render_template(
    "result.html",
    skills=detected_skills
)


if __name__ == "__main__":
    app.run(debug=True)