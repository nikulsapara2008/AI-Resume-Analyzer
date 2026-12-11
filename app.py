from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from resume_reader import extract_text, analyze_resume

import os
import uuid


app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:

        return render_template(
            "index.html",
            error="Please select a resume."
        )

    file = request.files["resume"]

    if file.filename == "":

        return render_template(
            "index.html",
            error="No file selected."
        )

    if not file.filename.lower().endswith(".pdf"):

        return render_template(
            "index.html",
            error="Only PDF files are allowed."
        )

    filename = secure_filename(file.filename)

    unique_filename = str(uuid.uuid4()) + "_" + filename

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        unique_filename
    )

    try:

        file.save(file_path)

        resume_text = extract_text(file_path)

        if not resume_text.strip():

            raise ValueError("No readable text found in PDF.")

        results = analyze_resume(resume_text)

        return render_template(
            "index.html",
            results=results,
            filename=filename
        )

    except Exception:

        return render_template(
            "index.html",
            error="Unable to analyze this PDF. Please try another PDF."
        )

    finally:

        if os.path.exists(file_path):

            os.remove(file_path)


@app.errorhandler(413)
def file_too_large(error):

    return render_template(
        "index.html",
        error="File size must be less than 5 MB."
    ), 413


if __name__ == "__main__":

    app.run(debug=True)