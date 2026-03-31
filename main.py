from skills import extract_skills, get_missing_skills
from preprocess import clean_text
from matcher import get_match_score

def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

import os

job = read_file('data/job_descriptions/job1.txt')
job_clean = clean_text(job)

results = []

resume_folder = 'data/resumes'

for file in os.listdir(resume_folder):
    if file.endswith('.txt'):
        path = os.path.join(resume_folder, file)
        resume = read_file(path)
        resume_clean = clean_text(resume)

        score = get_match_score(resume_clean, job_clean)

        # Extract skills
        resume_skills = extract_skills(resume_clean)
        job_skills = extract_skills(job_clean)

        # Missing skills
        missing_skills = get_missing_skills(resume_skills, job_skills)

        results.append((file, score, resume_skills, missing_skills))

# Sort by highest score
results.sort(key=lambda x: x[1], reverse=True)

print("\n--- Resume Ranking ---")

for file, score, skills, missing in results:
    print(f"\n{file} → {score}%")
    print(f"Skills: {skills}")
    print(f"Missing: {missing}")

