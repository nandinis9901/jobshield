from flask import Flask, render_template, request
from database import create_database, save_job_check, get_all_job_checks
from ai_model import ai_predict

app = Flask(__name__)

# Create database
create_database()


# Job risk detection function
def detect_job(description):

    text = description.lower()

    suspicious_words = [
        "registration fee",
        "pay money",
        "processing fee",
        "guaranteed income",
        "work from home",
        "no experience",
        "instant job",
        "security deposit",
        "advance payment",
        "earn money",
        "limited vacancies",
        "personal details",
        "whatsapp only",
        "send otp",
        "bank details",
        "gmail.com",
        "yahoo.com",
        "per day"
    ]

    reasons = []

    for word in suspicious_words:
        if word in text:
            reasons.append(word)

    score = min(len(reasons) * 20, 100)

    if score >= 60:
        status = "Suspicious Job"
    elif score >= 20:
        status = "Needs Review"
    else:
        status = "Looks Safe"

    return status, score, reasons


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Check job
@app.route("/check", methods=["POST"])
def check_job():

    job_title = request.form.get("job_title", "")
    company_name = request.form.get("company_name", "")
    description = request.form.get("description", "")

    # Check empty description
    if not description.strip():
        return render_template(
            "index.html",
            error="Please enter job description."
        )

    # Detect suspicious job (rule based)
    status, score, reasons = detect_job(description)

    # AI prediction
    ai_percent, ai_level = ai_predict(job_title, company_name, description)
    ai_percent = float(ai_percent)

    # Convert reasons into text for database
    reasons_text = ", ".join(reasons)

    # Save result in database
    save_job_check(
        description,
        status,
        score,
        reasons_text
    )

    # Display result
    return render_template(
        "index.html",
        job_title=job_title,
        company_name=company_name,
        description=description,
        status=status,
        score=score,
        reasons=reasons,
        ai_percent=ai_percent,
        ai_level=ai_level
    )


# History page
@app.route("/history")
def history():
    records = get_all_job_checks()
    return render_template("history.html", records=records)


# Run application
if __name__ == "__main__":
    app.run(debug=True)