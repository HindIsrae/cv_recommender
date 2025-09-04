import re, numpy as np
from .preprocess import clean
from .embed import embed
from .index import load_index, query

SKILL_PATTERNS = [
    r"python", r"sql", r"aws", r"react", r"docker", r"kubernetes",
    # extend with ESCO / O*NET lists
]

def extract_skills(text):
    skills = set()
    for pat in SKILL_PATTERNS:
        if re.search(rf"\b{pat}\b", text, flags=re.I): skills.add(pat.lower())
    return skills

def years_experience(text):
    years = re.findall(r"(\d+)\+?\s+years?", text, flags=re.I)
    return max(map(int, years)) if years else 0

def composite_score(emb_sim, cv_skills, job_skills, cv_exp, job_exp):
    """Tune weights as you test!"""
    skill_overlap = len(cv_skills & job_skills) / max(1, len(job_skills))
    exp_ratio     = min(cv_exp / max(1, job_exp), 1.0)
    return 0.60*emb_sim + 0.30*skill_overlap + 0.10*exp_ratio
