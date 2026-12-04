
import csv
from pathlib import Path
from datetime import datetime, timedelta

BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "data" / "email_sent_history.csv"

FOLLOWUP_DAYS = 7


def find_eligible_followups():

    if not HISTORY_FILE.exists():
        print("Email history file not found.")
        return

    with open(HISTORY_FILE, "r", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    today = datetime.now()
    eligible = []

    for record in records:

        if record.get("email_sent_status") != "sent":
            continue

        if record.get("replied", "").lower() in ("yes", "1"):
            continue

        if int(record.get("followup_count") or 0) > 0:
            continue

        timestamp = record.get("timestamp", "")

        try:
            sent_date = datetime.fromisoformat(timestamp)
        except ValueError:
            continue

        if today - sent_date >= timedelta(days=FOLLOWUP_DAYS):
            eligible.append(record)

    print("\n========== FOLLOW-UP ELIGIBILITY ==========")

    if not eligible:
        print("No eligible follow-ups found.")
        return

    for record in eligible:
        print(
            f"Eligible: {record.get('recruiter_name')} "
            f"({record.get('recruiter_email')})"
        )

    print(f"\nTotal eligible follow-ups: {len(eligible)}")
    print("Demo mode: No emails have been sent.")


if __name__ == "__main__":
    find_eligible_followups()
