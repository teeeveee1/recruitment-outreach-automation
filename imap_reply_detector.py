
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "data" / "email_sent_history.csv"
REPLIES_FILE = BASE_DIR / "data" / "replies.csv"


def check_replies():

    if not HISTORY_FILE.exists():
        print("Email history file not found.")
        return

    # Read simulated incoming replies
    if REPLIES_FILE.exists():
        with open(REPLIES_FILE, "r", encoding="utf-8-sig") as file:
            replies = list(csv.DictReader(file))
    else:
        replies = []

    replied_emails = {
        row["recruiter_email"].strip().lower()
        for row in replies
        if row.get("recruiter_email")
    }

    with open(HISTORY_FILE, "r", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    updated = 0

    for record in records:
        email = record.get("recruiter_email", "").strip().lower()

        if email in replied_emails:
            record["replied"] = "Yes"
            updated += 1

    if records:
        with open(HISTORY_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=records[0].keys())
            writer.writeheader()
            writer.writerows(records)

    print("\n========== REPLY DETECTION ==========")
    print(f"Replies matched: {updated}")
    print("Demo mode: No Gmail inbox was accessed.")


if __name__ == "__main__":
    check_replies()
