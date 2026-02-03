import streamlit as st
from utils.extract_text import extract_text
from utils.ats_logic import analyze_ats

st.set_page_config(page_title="ATS Resume Checker", layout="centered")

st.title("📄 ATS Resume Score Checker")

resume_file = st.file_uploader(
    "Upload Resume (PDF / DOCX / TXT)",
    type=["pdf", "docx", "txt"]
)

jd_text = st.text_area("Paste Job Description", height=250)

if st.button("Check ATS Score"):
    if not resume_file or not jd_text.strip():
        st.error("Please upload resume and paste job description")
    else:
        resume_text = extract_text(resume_file)
        result = analyze_ats(resume_text, jd_text)

        st.success(f"✅ ATS Score: {result['ats_score']}%")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Keywords")
            st.write(result["matched_keywords"])

        with col2:
            st.subheader("❌ Missing Keywords")
            st.write(result["missing_keywords"])
