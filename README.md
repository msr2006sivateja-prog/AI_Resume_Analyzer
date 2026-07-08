# AI Resume Analyzer

An AI-powered resume analysis web application built using Python and Flask.  
The application analyzes resumes against job descriptions, calculates ATS compatibility scores, identifies missing skills, and provides improvement suggestions.

## Features

- Upload resume in PDF format
- Extract resume text automatically
- Compare resume with job description
- Calculate ATS-style compatibility score
- Identify matching skills
- Detect missing skills
- Generate AI-based resume improvement feedback

## Tech Stack

- Python
- Flask
- HTML
- CSS
- PDFPlumber
- Google Gemini API

## Project Structure
AI_Resume_Analyzer/
│
├── app.py
├── requirements.txt
├── templates/
│ └── index.html
│
└── static/
└── style.css



---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-link>
```
### 2. Navigate to the project folder
```bash
cd AI_Resume_Analyzer
```
### 3. Install dependencies
```bash
pip install -r requirements.txt
```
### 4. Configure API Key
```bash
config.py
```
Add your Gemini API key:
```bash
API_KEY = "your_api_key_here"
```
### 5. Run the application
```bash
python app.py
```
###  How It Works
1. User uploads a resume PDF.
2. The application extracts text from the resume.
3. User provides a target job description.
4. The system compares resume content with job requirements.
5. ATS score and skill analysis are generated.
6. AI provides suggestions to improve the resume.

###  Analysis Output

The application provides:

1. ATS Compatibility Score.
2. Skills Found.
3. Missing Skills
4. Resume Improvement Suggestions
5. AI Generated Feedback

###  Resume Use Case

This project helps job seekers understand how well their resume matches a job description and provides actionable feedback to improve their chances of passing ATS screening systems.

###  Future Enhancements
1. User authentication
2. Database integration for storing analysis history
3. Resume ranking between multiple candidates
4. Automated resume improvement suggestions
5. Cloud deployment
6. Advanced NLP-based scoring

### Author
Siva Teja

### License

This project is created for educational and internship portfolio purposes.