from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join("static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
@app.route('/')
def home():
    return render_template('resume.html')


def text_to_list(text):
    if not text:
        return []
    return [line.strip() for line in text.splitlines() if line.strip()]


def get_suggested_skills(role):
    role_lower = role.lower()

    if "data" in role_lower or "analyst" in role_lower:
        return [
            "Python",
            "SQL",
            "Excel",
            "Power BI",
            "Data Cleaning",
            "Data Visualization",
            "Problem Solving",
            "Communication"
        ]
    elif "python" in role_lower or "developer" in role_lower or "software" in role_lower or "programmer" in role_lower:
        return [
            "Python",
            "Flask",
            "HTML",
            "CSS",
            "SQL",
            "Problem Solving",
            "Debugging",
            "Teamwork"
        ]
    elif "hr" in role_lower or "human resource" in role_lower or "recruit" in role_lower:
        return [
            "Communication",
            "Recruitment Support",
            "People Management",
            "Coordination",
            "MS Office",
            "Interpersonal Skills",
            "Teamwork",
            "Time Management"
        ]
    elif "marketing" in role_lower or "sales" in role_lower or "business development" in role_lower:
        return [
            "Communication",
            "Market Research",
            "Sales Support",
            "Presentation Skills",
            "Negotiation",
            "Customer Handling",
            "Teamwork",
            "Creativity"
        ]
    elif "finance" in role_lower or "account" in role_lower or "bank" in role_lower:
        return [
            "Accounting Basics",
            "Financial Reporting",
            "Excel",
            "Attention to Detail",
            "Numerical Ability",
            "Time Management",
            "Communication",
            "Problem Solving"
        ]
    else:
        return [
            "Communication",
            "Teamwork",
            "Problem Solving",
            "Adaptability",
            "Time Management",
            "Leadership",
            "MS Office",
            "Quick Learning"
        ]


def generate_summary(name, degree, role, company):
    role_lower = role.lower()

    if "data" in role_lower or "analyst" in role_lower:
        return (
            f"A detail-oriented {degree} graduate aspiring to work as a {role} in {company}. "
            f"Strongly interested in data analysis, report generation, dashboard creation, and turning raw data into meaningful insights. "
            f"Eager to apply analytical thinking, technical skills, and continuous learning in a professional environment."
        )
    elif "python" in role_lower or "developer" in role_lower or "software" in role_lower or "programmer" in role_lower:
        return (
            f"A motivated {degree} graduate seeking an opportunity as a {role} in {company}. "
            f"Interested in software development, coding, debugging, and building practical solutions through technology. "
            f"Eager to contribute with problem-solving ability, dedication, and a strong interest in continuous technical improvement."
        )
    elif "hr" in role_lower or "human resource" in role_lower or "recruit" in role_lower:
        return (
            f"A dedicated {degree} graduate looking to begin a career as a {role} in {company}. "
            f"Interested in people coordination, communication, recruitment support, and maintaining positive workplace relationships. "
            f"Eager to contribute with responsibility, interpersonal skills, and a willingness to learn professional HR practices."
        )
    elif "marketing" in role_lower or "sales" in role_lower or "business development" in role_lower:
        return (
            f"An enthusiastic {degree} graduate seeking to work as a {role} in {company}. "
            f"Interested in marketing support, customer engagement, communication, and business growth activities. "
            f"Eager to contribute with creativity, confidence, adaptability, and strong willingness to learn in a dynamic work environment."
        )
    elif "finance" in role_lower or "account" in role_lower or "bank" in role_lower:
        return (
            f"A focused {degree} graduate aspiring to secure a role as a {role} in {company}. "
            f"Interested in financial processes, reporting, accuracy, and analytical work related to accounts and finance functions. "
            f"Eager to contribute with attention to detail, responsibility, and commitment to professional growth."
        )
    else:
        return (
            f"A motivated {degree} graduate seeking to begin a strong professional career as a {role} in {company}. "
            f"Skilled in learning quickly, adapting to new environments, and applying academic knowledge in a practical way. "
            f"Eager to contribute with dedication, responsibility, and continuous improvement in a professional workplace."
        )


def generate_objective(role, company):
    return (
        f"To obtain a challenging opportunity as a {role} in {company}, where I can apply my knowledge, "
        f"enhance my professional skills, and contribute with commitment, sincerity, and a strong willingness to learn. "
        f"My aim is to grow as a valuable professional while supporting the success of the organization."
    )


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        action = request.form.get("action", "generate")
        existing_photo = request.form.get("existing_photo", "")
        photo_name = existing_photo

        if "photo" in request.files:
            photo = request.files["photo"]
            if photo and photo.filename.strip() != "":
                filename = secure_filename(photo.filename)
                photo_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                photo.save(photo_path)
                photo_name = filename

        name = request.form.get("name", "")
        phone = request.form.get("phone", "")
        email = request.form.get("email", "")
        address = request.form.get("address", "")
        degree = request.form.get("degree", "")
        role = request.form.get("role", "")
        company = request.form.get("company", "")
        skills = request.form.get("skills", "")
        education = request.form.get("education", "")
        cgpa = request.form.get("cgpa", "")
        internship = request.form.get("internship", "")
        projects = request.form.get("projects", "")
        extra_links = request.form.get("extra_links", "")

        suggested_skills = get_suggested_skills(role)

        if action == "edit":
            summary = request.form.get("summary", "")
            objective = request.form.get("objective", "")
        else:
            summary = generate_summary(name, degree, role, company)
            objective = generate_objective(role, company)

        data = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address,
            "degree": degree,
            "role": role,
            "company": company,
            "skills": text_to_list(skills),
            "skills_text": skills,
            "education": education,
            "cgpa": cgpa,
            "internship": text_to_list(internship),
            "internship_text": internship,
            "projects": text_to_list(projects),
            "projects_text": projects,
            "extra_links": text_to_list(extra_links),
            "extra_links_text": extra_links,
            "summary": summary,
            "objective": objective,
            "photo": photo_name,
            "suggested_skills": suggested_skills
        }

        return render_template("resume.html", data=data)

    return render_template("resume.html", data=None)


@app.route("/print_resume", methods=["POST"])
def print_resume():
    role = request.form.get("role", "")
    data = {
        "name": request.form.get("name", ""),
        "phone": request.form.get("phone", ""),
        "email": request.form.get("email", ""),
        "address": request.form.get("address", ""),
        "degree": request.form.get("degree", ""),
        "role": role,
        "company": request.form.get("company", ""),
        "skills": text_to_list(request.form.get("skills", "")),
        "skills_text": request.form.get("skills", ""),
        "education": request.form.get("education", ""),
        "cgpa": request.form.get("cgpa", ""),
        "internship": text_to_list(request.form.get("internship", "")),
        "internship_text": request.form.get("internship", ""),
        "projects": text_to_list(request.form.get("projects", "")),
        "projects_text": request.form.get("projects", ""),
        "extra_links": text_to_list(request.form.get("extra_links", "")),
        "extra_links_text": request.form.get("extra_links", ""),
        "summary": request.form.get("summary", ""),
        "objective": request.form.get("objective", ""),
        "photo": request.form.get("existing_photo", ""),
        "suggested_skills": get_suggested_skills(role)
    }

    return render_template("resume.html", data=data, print_view=True)


if __name__ == "__main__":
   import os
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)
