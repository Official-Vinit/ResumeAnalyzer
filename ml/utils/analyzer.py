import re
from skills_db import SKILLS_DB


ACTION_VERBS = [
    "built", "developed", "designed", "implemented", "created",
    "optimized", "deployed", "led", "improved", "engineered",
    "integrated", "automated", "analyzed", "delivered"
]

PROJECT_KEYWORDS = [
    "project", "projects", "application", "app", "system",
    "platform", "dashboard", "website", "portal"
]

EXPERIENCE_KEYWORDS = [
    "experience", "internship", "intern", "worked", "responsible",
    "role", "team", "developer", "engineer"
]

EDUCATION_KEYWORDS = [
    "b.tech", "btech", "b.e", "be", "m.tech", "mtech",
    "university", "college", "cgpa", "degree", "education"
]

CERTIFICATION_KEYWORDS = [
    "certification", "certified", "certificate", "aws certified",
    "google cloud", "microsoft certified"
]


def normalize_text(text: str) -> str:
    text = text.lower()

    replacements = {
        "node.js": "nodejs",
        "node js": "nodejs",
        "react.js": "react",
        "mongo db": "mongodb",
        "machine-learning": "machine learning",
        "deep-learning": "deep learning",
        "scikit learn": "scikit-learn",
        "restful api": "rest api"
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    text = re.sub(r"[^a-zA-Z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_skills(text: str):
    normalized_text = normalize_text(text)
    found_skills = set()

    for skill in SKILLS_DB:
        normalized_skill = normalize_text(skill)
        pattern = r"\b" + re.escape(normalized_skill) + r"\b"

        if re.search(pattern, normalized_text):
            found_skills.add(normalized_skill)

    return sorted(list(found_skills))


def count_keyword_hits(text: str, keywords: list) -> int:
    normalized_text = normalize_text(text)
    count = 0

    for keyword in keywords:
        normalized_keyword = normalize_text(keyword)
        pattern = r"\b" + re.escape(normalized_keyword) + r"\b"
        if re.search(pattern, normalized_text):
            count += 1

    return count


def count_action_verbs(text: str) -> int:
    normalized_text = normalize_text(text)
    count = 0

    for verb in ACTION_VERBS:
        pattern = r"\b" + re.escape(verb) + r"\b"
        matches = re.findall(pattern, normalized_text)
        count += len(matches)

    return count


def compute_skill_match_score(resume_skills: list, jd_skills: list) -> float:
    if len(jd_skills) == 0:
        return 0.0

    matched = set(resume_skills) & set(jd_skills)
    return round((len(matched) / len(jd_skills)) * 100, 2)


def compute_project_score(resume_text: str) -> float:
    project_hits = count_keyword_hits(resume_text, PROJECT_KEYWORDS)
    action_verb_hits = count_action_verbs(resume_text)

    raw_score = min(project_hits * 10 + action_verb_hits * 2, 100)
    return round(raw_score, 2)


def compute_experience_score(resume_text: str) -> float:
    experience_hits = count_keyword_hits(resume_text, EXPERIENCE_KEYWORDS)
    action_verb_hits = count_action_verbs(resume_text)

    raw_score = min(experience_hits * 15 + action_verb_hits * 2, 100)
    return round(raw_score, 2)


def compute_education_cert_score(resume_text: str) -> float:
    education_hits = count_keyword_hits(resume_text, EDUCATION_KEYWORDS)
    certification_hits = count_keyword_hits(resume_text, CERTIFICATION_KEYWORDS)

    raw_score = min(education_hits * 20 + certification_hits * 20, 100)
    return round(raw_score, 2)


def generate_suggestions(
    resume_text: str,
    jd_skills: list,
    matched_skills: list,
    missing_skills: list,
    project_score: float,
    experience_score: float,
    education_cert_score: float
):
    suggestions = []

    if missing_skills:
        suggestions.append(
            f"Consider adding or highlighting these missing skills if you genuinely know them: {', '.join(missing_skills)}."
        )

    if project_score < 30:
        suggestions.append(
            "Add stronger project details with technologies used, features built, and measurable outcomes."
        )

    if experience_score < 30:
        suggestions.append(
            "Use stronger experience-focused language such as built, developed, deployed, optimized, or implemented."
        )

    if education_cert_score < 20:
        suggestions.append(
            "Clearly mention your degree, college, and any relevant certifications."
        )

    action_verb_hits = count_action_verbs(resume_text)
    if action_verb_hits < 5:
        suggestions.append(
            "Improve bullet points by starting them with action verbs and measurable impact."
        )

    if len(matched_skills) == 0 and len(jd_skills) > 0:
        suggestions.append(
            "Your resume appears poorly aligned with this job description. Tailor the resume specifically for this role."
        )

    if not suggestions:
        suggestions.append(
            "Your resume shows decent alignment. Focus on improving clarity, quantifying impact, and tailoring the summary for the target role."
        )

    return suggestions


def analyze_resume_and_jd(resume_text: str, job_description: str):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    matched_skills = sorted(list(set(resume_skills) & set(jd_skills)))
    missing_skills = sorted(list(set(jd_skills) - set(resume_skills)))

    skill_match_score = compute_skill_match_score(resume_skills, jd_skills)
    project_score = compute_project_score(resume_text)
    experience_score = compute_experience_score(resume_text)
    education_cert_score = compute_education_cert_score(resume_text)

    final_score = round(
        (0.70 * skill_match_score) +
        (0.10 * project_score) +
        (0.10 * experience_score) +
        (0.10 * education_cert_score),
        2
    )

    suggestions = generate_suggestions(
        resume_text=resume_text,
        jd_skills=jd_skills,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        project_score=project_score,
        experience_score=experience_score,
        education_cert_score=education_cert_score
    )

    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_score": skill_match_score,
        "project_score": project_score,
        "experience_score": experience_score,
        "education_cert_score": education_cert_score,
        "final_score": final_score,
        "suggestions": suggestions
    }