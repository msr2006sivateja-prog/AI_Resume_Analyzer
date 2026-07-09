from google import genai
from config import API_KEY

from flask import Flask, render_template, request
import pdfplumber

app = Flask(__name__)
client = genai.Client(api_key=API_KEY)
def analyze_resume(resume_text, job_description):

    skills = [
        "python", "java", "sql", "html", "css",
        "javascript", "flask", "react",
        "mongodb", "mysql", "git", "aws"
    ]

    resume = resume_text.lower()
    jd = job_description.lower()

    found = []
    missing = []

    for skill in skills:
        if skill in resume:
            found.append(skill)

        if skill in jd and skill not in resume:
            missing.append(skill)

    required = len([s for s in skills if s in jd])

    if required == 0:
        score = 100
    else:
        score = int(((required - len(missing)) / required) * 100)

    return score, found, missing
import json

def get_ai_analysis(resume_text, job_description):

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze the resume against the given job description.

Return ONLY valid JSON.

{{
    "ats_score": 90,
    "summary":"",

    "strengths":[
        "",
        "",
        ""
    ],

    "weaknesses":[
        "",
        "",
        ""
    ],

    "matching_skills":[
        "",
        ""
    ],

    "missing_skills":[
        "",
        ""
    ],

    "suggestions":[
        "",
        "",
        ""
    ],

    "interview_questions":[
        "",
        "",
        ""
    ],

    "career_roles":[
        "",
        "",
        ""
    ]
}}

Resume

{resume_text}

Job Description

{job_description}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        text = response.text.strip()

        # Remove markdown if Gemini wraps JSON
        text = text.replace("```json", "").replace("```", "").strip()

        return json.loads(text)

    except Exception as e:
        print(e)
        return None
@app.route("/", methods=["GET", "POST"])
def home():

    resume_text = ""
    score = None
    found = []
    missing = []
    ai_result = ""

    if request.method == "POST":

        file = request.files["resume"]
        job_description = request.form["job_description"]

        if file:

            with pdfplumber.open(file) as pdf:

                for page in pdf.pages:
                    text = page.extract_text()

                    if text:
                        resume_text += text

            # Your ATS score
            score, found, missing = analyze_resume(
                resume_text,
                job_description
            )

            # Gemini AI analysis
            ai_result = get_ai_analysis(
                resume_text,
                job_description
            )

    return render_template(
        "index.html",
        resume_text=resume_text,
        score=score,
        found=found,
        missing=missing,
        ai_result=ai_result
    )
if __name__ == "__main__":
    app.run(debug=True)