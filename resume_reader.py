from pypdf import PdfReader
import re


SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Analysis",
    "Data Science",
    "Flask",
    "Django",
    "React",
    "NumPy",
    "Pandas",
    "TensorFlow",
    "PyTorch"
]


def extract_text(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text() or ""

        text += page_text + "\n"

    return text


def analyze_resume(text):

    found_skills = []
    missing_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):

            found_skills.append(skill)

        else:

            missing_skills.append(skill)

    total_skills = len(SKILLS)

    percentage = round(
        (len(found_skills) / total_skills) * 100,
        2
    )

    return {
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "percentage": percentage,
        "total_skills": total_skills
    }