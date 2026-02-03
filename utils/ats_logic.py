import re
from utils.skills import SKILLS

def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    return re.sub(r"\s+", " ", text)

def extract_skills(text: str) -> set:
    text = normalize(text)
    found = set()

    for skill in SKILLS:
        if skill in text:
            found.add(skill)

    return found

def analyze_ats(resume_text: str, jd_text: str):
    jd_skills = extract_skills(jd_text)
    resume_skills = extract_skills(resume_text)

    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    score = int((len(matched) / len(jd_skills)) * 100) if jd_skills else 0

    return {
        "ats_score": score,
        "matched_keywords": sorted(matched),
        "missing_keywords": sorted(missing)
    }
