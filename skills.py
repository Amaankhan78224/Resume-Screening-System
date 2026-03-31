# skills.py

def extract_skills(text):
    skills_list = [
        "python", "sql", "excel", "power bi", "tableau",
        "java", "c++", "communication", "data analysis",
        "machine learning", "statistics"
    ]

    found_skills = []

    text = text.lower()

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def get_missing_skills(resume_skills, job_skills):
    return list(set(job_skills) - set(resume_skills))