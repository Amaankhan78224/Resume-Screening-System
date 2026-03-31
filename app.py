import streamlit as st
from preprocess import clean_text
from matcher import get_match_score
from skills import extract_skills, get_missing_skills
import PyPDF2
import docx

st.set_page_config(page_title="Resume Screener", layout="wide")

st.title("Resume Screening System")

# ---------------- SIDEBAR SETTINGS ----------------
st.sidebar.header("⚙️ Settings")

MIN_SCORE = st.sidebar.slider(
    "Minimum Score Threshold",
    min_value=0,
    max_value=100,
    value=25
)

TOP_N = st.sidebar.slider(
    "Top Candidates to Show",
    min_value=1,
    max_value=10,
    value=3
)

st.sidebar.markdown("---")
st.sidebar.write("Adjust filters to simulate ATS behavior")

# ---------------- INPUT ----------------
job_input = st.text_area("Paste Job Description")

uploaded_files = st.file_uploader(
    "Upload Resumes",
    type=["txt", "pdf", "docx"],
    accept_multiple_files=True
)

# ---------------- BUTTON ----------------
if st.button("Analyze"):

    if not job_input:
        st.warning("Please enter a job description")

    elif not uploaded_files:
        st.warning("Please upload at least one resume")

    else:
        job_clean = clean_text(job_input)

        results = []

        # ---------- PROCESS EACH FILE ----------
        for file in uploaded_files:

            # READ FILE
            if file.type == "application/pdf":
                pdf_reader = PyPDF2.PdfReader(file)
                resume = ""
                for page in pdf_reader.pages:
                    text = page.extract_text()
                    if text:
                        resume += text

            elif file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                doc = docx.Document(file)
                resume = ""
                for para in doc.paragraphs:
                    resume += para.text + " "

            else:  # TXT
                resume = file.read().decode("utf-8")

            # CLEAN
            resume_clean = clean_text(resume)

            # SCORE
            score = get_match_score(resume_clean, job_clean)

            # SKILLS
            resume_skills = extract_skills(resume_clean)
            job_skills = extract_skills(job_clean)

            # MISSING
            missing = get_missing_skills(resume_skills, job_skills)

            results.append((file.name, score, resume_skills, missing))

        # ---------- SORT ----------
        results.sort(key=lambda x: x[1], reverse=True)

        # ---------- TOP CANDIDATES (ALWAYS FROM ALL) ----------
        st.subheader("🏆 Top Candidates")

        top_candidates = results[:TOP_N]

        for name, score, skills, missing in top_candidates:
            st.success(f"{name} → {score}%")
            st.write(f"Skills: {skills}")

            if missing:
                st.warning(f"Missing: {missing}")
            else:
                st.success("All required skills present")

        # ---------- FILTER ----------
        filtered_results = [r for r in results if r[1] >= MIN_SCORE]

        # ---------- OTHER QUALIFIED ----------
        st.subheader("📊 Other Qualified Candidates")

        others = [r for r in filtered_results if r not in top_candidates]

        if others:
            for name, score, skills, missing in others:
                st.markdown(f"### {name} → {score}%")
                st.write(f"Skills: {skills}")

                if missing:
                    st.error(f"Missing Skills: {missing}")
                else:
                    st.success("All required skills present")
        else:
            st.write("No additional qualified candidates")

        # ---------- REJECTED ----------
        st.subheader("❌ Rejected (Below Threshold)")

        rejected = [r for r in results if r[1] < MIN_SCORE]

        if rejected:
            for name, score, _, _ in rejected:
                st.markdown(f"{name} → {score}%")
        else:
            st.write("No rejected candidates")