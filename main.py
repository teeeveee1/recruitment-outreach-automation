
import subprocess
import sys
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def run_component(filename, description):
    print(f"\n{'=' * 50}")
    print(description)
    print("=" * 50)

    result = subprocess.run(
        [sys.executable, str(BASE_DIR / filename)],
        cwd=BASE_DIR
    )

    if result.returncode != 0:
        print(f"\nError while running {filename}")
        return False

    return True


def show_analytics():
    history_file = BASE_DIR / "data" / "email_sent_history.csv"

    print("\n========== CAMPAIGN ANALYTICS ==========")

    if not history_file.exists():
        print("No outreach history found.")
        return

    with open(history_file, "r", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    total = len(records)
    drafts = sum(
        1 for row in records
        if row.get("email_sent_status") == "DRAFT"
    )
    replies = sum(
        1 for row in records
        if row.get("replied", "").lower() == "yes"
    )

    print(f"Total outreach records: {total}")
    print(f"Email drafts created: {drafts}")
    print(f"Replies recorded: {replies}")
    print("Actual emails sent: 0 (demo mode)")


def main():
    print("\nJC STAFFING - RECRUITMENT & OUTREACH AUTOMATION")
    print("Starting recruitment pipeline...")

    components = [
        ("linkedin_scraper.py", "STEP 1: Finding matching recruiters"),
        ("resume_customizer.py", "STEP 2: Customizing candidate resume"),
        ("gmail_sender.py", "STEP 3: Generating recruiter email drafts")
    ]

    for filename, description in components:
        success = run_component(filename, description)

        if not success:
            print("\nPipeline stopped because a component failed.")
            return

    show_analytics()

    print("\nPipeline completed successfully!")


if __name__ == "__main__":
    main()
