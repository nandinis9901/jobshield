import re

def detect_job(job_title, company, description):

    text = (job_title + " " + company + " " + description).lower()

    suspicious_words = [
        "registration fee",
        "pay money",
        "processing fee",
        "guaranteed job",
        "no interview",
        "easy money",
        "send otp",
        "security deposit",
        "pay to apply"
    ]

    reasons = []

    for word in suspicious_words:

        matches = re.finditer(re.escape(word), text)

        for match in matches:

            before = text[:match.start()]
            previous_words = before.split()[-3:]

            negations = [
                "no", "not", "never", "without",
                "don't", "dont", "doesn't", "doesnt"
            ]

            if any(n in previous_words for n in negations):
                continue

            reason = "Suspicious words found: " + word

            if reason not in reasons:
                reasons.append(reason)

            break

    if reasons:
        return {
            "result": "Fake Job Alert",
            "status": "Suspicious",
            "reasons": reasons
        }

    return {
        "result": "Job Looks Safe",
        "status": "Safe",
        "reasons": ["No common scam keywords detected."]
    }