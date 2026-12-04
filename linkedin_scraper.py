
import csv
import os
from datetime import datetime

DATA_FILE = "data/recruiters.csv"

# Sample recruiter posts for testing
SAMPLE_POSTS = [
    {
        "recruiter_name": "John Smith",
        "recruiter_email": "john.smith@example.com",
        "role": "Python Developer",
        "post_url": "https://example.com/job/1",
        "job_description": "Python Developer C2C contract in Dallas, TX. Requires Python, Django and SQL."
    },
    {
        "recruiter_name": "Sarah Miller",
        "recruiter_email": "sarah@example.com",
        "role": "Java Developer",
        "post_url": "https://example.com/job/2",
        "job_description": "Java Developer C2C contract in New York, USA."
    },
    {
        "recruiter_name": "David Brown",
        "recruiter_email": "david@example.com",
        "role": "Python Developer",
        "post_url": "https://example.com/job/3",
        "job_description": "Python Developer fulltime position in India."
    }
]


def matches_job(post, target_role):
    description = post["job_description"].lower()
    role = post["role"].lower()

    # Check role match
    if target_role.lower() not in role:
        return False

    # Check contract type
    if "c2c" not in description:
        return False

    # Exclude irrelevant opportunities
    excluded = ["fulltime", "hotlist", "bench", "available consultants"]

    if any(word in description for word in excluded):
        return False

    # Check US location
    us_locations = ["usa", "united states", "tx", "dallas",
                    "new york", "california", "texas"]

    if not any(location in description for location in us_locations):
        return False

    return True


def save_recruiters(recruiters):
    os.makedirs("data", exist_ok=True)

    fields = [
        "recruiter_name",
        "recruiter_email",
        "role",
        "post_url",
        "job_description",
        "email_sent_status",
        "timestamp"
    ]

    existing_emails = set()

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", newline="", encoding="utf-8-sig") as file:
            existing_emails = {
                row["recruiter_email"].lower()
                for row in csv.DictReader(file)
            }

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)

        if os.path.getsize(DATA_FILE) == 0:
            writer.writeheader()

        for recruiter in recruiters:
            if recruiter["recruiter_email"].lower() in existing_emails:
                continue

            writer.writerow({
                **recruiter,
                "email_sent_status": "pending",
                "timestamp": datetime.now().isoformat(timespec="seconds")
            })

            existing_emails.add(recruiter["recruiter_email"].lower())


def scrape_recruiters(target_role):
    print(f"\nSearching for: {target_role}")

    matched = [
        post for post in SAMPLE_POSTS
        if matches_job(post, target_role)
    ]

    save_recruiters(matched)

    print(f"Found {len(matched)} matching opportunities.")

    for recruiter in matched:
        print(
            f"{recruiter['recruiter_name']} - "
            f"{recruiter['role']} - "
            f"{recruiter['recruiter_email']}"
        )

    return matched


if __name__ == "__main__":
    scrape_recruiters("Python Developer")
