def calculate_ats_score(resume_text, jd_text):
    resume_words = set(resume_text.split())
    jd_words = set(jd_text.split())

    matched = resume_words & jd_words
    missing = jd_words - resume_words

    score = int((len(matched) / len(jd_words)) * 100) if jd_words else 0

    return score, list(missing)
