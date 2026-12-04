
import csv
from pathlib import Path
from html import escape

BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "data" / "email_sent_history.csv"
OUTPUT_FILE = BASE_DIR / "analytics_report.html"


def generate_report():

    records = []

    if HISTORY_FILE.exists():
        with open(HISTORY_FILE, "r", encoding="utf-8-sig") as file:
            records = list(csv.DictReader(file))

    total = len(records)
    drafts = sum(
        1 for r in records
        if r.get("email_sent_status") == "DRAFT"
    )
    sent = sum(
        1 for r in records
        if r.get("email_sent_status") == "sent"
    )
    replies = sum(
        1 for r in records
        if r.get("replied", "").lower() in ("yes", "1")
    )

    rows = ""

    for r in records:
        rows += f"""
        <tr>
            <td>{escape(r.get('recruiter_name', ''))}</td>
            <td>{escape(r.get('recruiter_email', ''))}</td>
            <td>{escape(r.get('role', ''))}</td>
            <td>{escape(r.get('email_sent_status', ''))}</td>
            <td>{escape(r.get('replied', 'No'))}</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>JC Staffing Analytics</title>
        <style>
            body {{
                background: #101827;
                color: white;
                font-family: Arial;
                padding: 35px;
            }}
            h1 {{ color: #60a5fa; }}
            .cards {{
                display: flex;
                gap: 20px;
                flex-wrap: wrap;
            }}
            .card {{
                background: #1e293b;
                padding: 25px;
                border-radius: 12px;
                min-width: 140px;
            }}
            .number {{
                font-size: 30px;
                color: #38bdf8;
            }}
            table {{
                width: 100%;
                margin-top: 30px;
                border-collapse: collapse;
            }}
            th, td {{
                padding: 14px;
                text-align: left;
                border-bottom: 1px solid #334155;
            }}
            th {{ color: #60a5fa; }}
        </style>
    </head>
    <body>
        <h1>JC Staffing — Outreach Analytics</h1>
        <p>Recruitment campaign performance report</p>

        <div class="cards">
            <div class="card">
                <p>Total Records</p>
                <div class="number">{total}</div>
            </div>
            <div class="card">
                <p>Email Drafts</p>
                <div class="number">{drafts}</div>
            </div>
            <div class="card">
                <p>Emails Sent</p>
                <div class="number">{sent}</div>
            </div>
            <div class="card">
                <p>Replies</p>
                <div class="number">{replies}</div>
            </div>
        </div>

        <h2>Outreach History</h2>
        <table>
            <tr>
                <th>Recruiter</th>
                <th>Email</th>
                <th>Role</th>
                <th>Status</th>
                <th>Replied</th>
            </tr>
            {rows}
        </table>

        <p>Demo report — draft records are not actual sent emails.</p>
    </body>
    </html>
    """

    OUTPUT_FILE.write_text(html, encoding="utf-8")
    print(f"Analytics report saved: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_report()
