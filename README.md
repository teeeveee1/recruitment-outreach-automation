
# JC Staffing – Recruitment and Outreach Automation

## Overview
A Python-based recruitment automation prototype designed to identify matching C2C opportunities, customize candidate resumes using Gemini AI, generate recruiter outreach emails and track campaign activity.

## Technologies
- Python
- Google Gemini API
- CSV for data storage
- HTML and CSS for analytics
- python-dotenv

## Main Features
1. Recruiter opportunity filtering
2. Candidate profile configuration
3. AI-powered resume customization
4. Personalized recruiter email drafting
5. Duplicate outreach prevention
6. CSV-based outreach history
7. Follow-up eligibility checking
8. Reply tracking prototype
9. HTML analytics dashboard

## Project Execution
Activate the virtual environment and run:

    python main.py

Generate analytics separately:

    python analytics.py

Check follow-up eligibility:

    python followup_sender.py

Check reply records:

    python imap_reply_detector.py

## Project Structure
- main.py – Main pipeline
- client_config.py – Candidate configuration
- linkedin_scraper.py – Recruiter filtering
- resume_customizer.py – Gemini resume customization
- gmail_sender.py – Email draft generation
- followup_sender.py – Follow-up eligibility
- imap_reply_detector.py – Reply tracking prototype
- analytics.py – HTML analytics
- clients/ – Candidate resumes
- data/ – CSV records
- scratch/ – Generated resume output

## Current Prototype Limitations
- Recruiter discovery uses sample data, not live LinkedIn scraping.
- Emails are generated as drafts; Gmail SMTP delivery is not enabled.
- Follow-up eligibility is checked, but threaded emails are not sent.
- Reply tracking uses a sample replies CSV, not a live Gmail IMAP connection.
- Resume customization currently generates a text file rather than a formatted DOCX/PDF.

## Security
API keys are stored in a local .env file and should never be committed to version control.
