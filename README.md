# Resume Screening System

A simple resume screening tool that compares multiple resumes against a job description and ranks candidates based on relevance.

The goal of this project was to simulate how an ATS (Applicant Tracking System) works at a basic level — filtering, scoring, and shortlisting candidates.


## Features

* Upload multiple resumes at once
* Supports PDF, DOCX, and TXT formats
* Calculates match score based on job description
* Extracts skills from resumes
* Highlights missing skills
* Ranks candidates based on relevance
* Allows configurable filtering (minimum score & top candidates)


## How It Works

1. The job description is cleaned and processed
2. Each resume is parsed depending on its format:

   * PDF → using PyPDF2
   * DOCX → using python-docx
   * TXT → direct reading
3. Skills are extracted using keyword matching
4. A match score is calculated between resume and job description
5. Candidates are ranked and filtered based on score


## Tech Stack

* Python
* Streamlit
* PyPDF2
* python-docx
* Basic NLP (text cleaning + keyword matching)


## Project Structure

```
Resume_Screener/
│
├── src/
│   ├── app.py
│   ├── preprocess.py
│   ├── matcher.py
│   ├── skills.py
│
├── data/
│   ├── resumes/
│   ├── job_descriptions/
│
├── requirements.txt
└── README.md
```


## Installation & Setup

Clone the repository:

```
git clone https://github.com/your-username/resume-screening-system.git
cd resume-screening-system
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the app:

```
streamlit run src/app.py
```

---

## Usage

* Paste a job description
* Upload one or more resumes
* Adjust filters from the sidebar
* Click "Analyze" to see ranked results


## Limitations

* Uses keyword-based matching (not semantic understanding)
* PDF parsing may not always be accurate for complex layouts
* Skill extraction depends on predefined keywords


## Future Improvements

* Use NLP techniques like TF-IDF or embeddings
* Improve skill extraction with ML models
* Add better UI visualizations (charts, graphs)
* Integrate database for storing resumes

## Author

Amaan Khan

## Notes

This project is meant for learning purposes and to understand how basic resume screening systems work.

