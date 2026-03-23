import re
from skills_db import SKILLS_DB


def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_skills(text: str):
    normalized_text = normalize_text(text)
    found_skills = set()

    for skill in SKILLS_DB:
        skill_normalized = skill.lower()
        if skill_normalized in normalized_text:
            # normalize node.js → nodejs for cleaner output
            if skill_normalized == "node.js":
                found_skills.add("nodejs")
            else:
                found_skills.add(skill_normalized)

    return sorted(list(found_skills))


def analyze_resume_and_jd(resume_text: str, job_description: str):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    matched_skills = sorted(list(set(resume_skills) & set(jd_skills)))
    missing_skills = sorted(list(set(jd_skills) - set(resume_skills)))

    if len(jd_skills) == 0:
        match_score = 0
    else:
        match_score = round((len(matched_skills) / len(jd_skills)) * 100, 2)

    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_score": match_score
    }