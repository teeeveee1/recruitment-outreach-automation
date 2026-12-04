
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

BASE_DIR = Path(__file__).resolve().parent
RESUME_FILE = BASE_DIR / "clients" / "demo_resume.txt"
OUTPUT_FILE = BASE_DIR / "scratch" / "customized_resume.txt"

# Initialize Gemini
client = genai.Client(api_key=API_KEY)


def customize_resume(job_description):

    if not RESUME_FILE.exists():
        raise FileNotFoundError("Sample resume not found.")

    with open(RESUME_FILE, "r", encoding="utf-8") as file:
        resume = file.read()

    prompt = f"""
    You are a professional resume customization assistant.

    Customize the following resume for the given job description.

    RULES:
    1. Never invent experience, qualifications or skills.
    2. Preserve all factual information.
    3. Highlight relevant existing skills.
    4. Improve professional wording.
    5. Use clear resume formatting.
    6. Return only the customized resume.

    ORIGINAL RESUME:
    {resume}

    JOB DESCRIPTION:
    {job_description}
    """

    print("\nSending resume to Gemini...")

    response = None

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )
            break

        except Exception as error:
            if "503" in str(error) and attempt < 2:
                print("Gemini is busy. Retrying in 10 seconds...")
                time.sleep(10)
            else:
                raise

    if not response or not response.text:
        raise ValueError("Gemini returned an empty response.")

    customized_resume = response.text

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(customized_resume)

    print("\nResume customized successfully!")
    print(f"Saved at: {OUTPUT_FILE}")

    return customized_resume


if __name__ == "__main__":

    sample_job = """
    Python Developer - C2C Contract
    Location: Dallas, Texas

    Requirements:
    Python, Django, SQL, REST APIs
    Backend development experience.
    """

    result = customize_resume(sample_job)

    print("\n--- CUSTOMIZED RESUME ---\n")
    print(result)
