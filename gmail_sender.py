
import csv
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent

RECRUITERS_FILE = BASE_DIR / "data" / "recruiters.csv"
HISTORY_FILE = BASE_DIR / "data" / "email_sent_history.csv"


def generate_email(recruiter, candidate):

    subject = f"Candidate Submission - {recruiter['role']}"

    message = f"""
Hi {recruiter['recruiter_name']},

I came across your requirement for a {recruiter['role']}.

We have a candidate, {candidate}, whose profile may be
a suitable match for this opportunity.

Please let me know if you would be interested in
reviewing the candidate's profile.

Best regards,
Recruitment Team
"""

    return subject, message.strip()


def send_outreach():

    if not RECRUITERS_FILE.exists():
        print("Recruiter file not found.")
        return

    with open(RECRUITERS_FILE, "r", encoding="utf-8-sig") as file:
        recruiters = list(csv.DictReader(file))

    if HISTORY_FILE.exists():
        with open(HISTORY_FILE, "r", encoding="utf-8-sig") as file:
            history = list(csv.DictReader(file))
    else:
        history = []

    existing_emails = {
        row["recruiter_email"].lower()
        for row in history
        if row.get("recruiter_email")
    }

    new_records = []

    for recruiter in recruiters:

        email = recruiter.get("recruiter_email", "").strip()

        if not email or email.lower() in existing_emails:
            print(f"Skipping duplicate: {email}")
            continue

        candidate = "Alex Johnson"

        subject, message = generate_email(recruiter, candidate)

        print("\n--- EMAIL DRAFT ---")
        print("To:", email)
        print("Subject:", subject)
        print(message)

        new_records.append({
            "recruiter_name": recruiter.get("recruiter_name", ""),
            "recruiter_email": email,
            "role": recruiter.get("role", ""),
            "post_url": recruiter.get("post_url", ""),
            "candidate": candidate,
            "email_sent_status": "DRAFT",
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "subject": subject,
            "message_id": "",
            "followup_count": "0",
            "last_followup_at": "",
            "replied": "No"
        })

        existing_emails.add(email.lower())

    if new_records:
        fieldnames = [
            "recruiter_name", "recruiter_email", "role", "post_url",
            "candidate", "email_sent_status", "timestamp", "subject",
            "message_id", "followup_count", "last_followup_at", "replied"
        ]

        file_exists = HISTORY_FILE.exists() and HISTORY_FILE.stat().st_size > 0

        with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if not file_exists:
                writer.writeheader()

            writer.writerows(new_records)

        print(f"\n{len(new_records)} email drafts saved to history.")
    else:
        print("\nNo new email drafts to create.")


if __name__ == "__main__":
    send_outreach()
