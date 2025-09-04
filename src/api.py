from fastapi import FastAPI
from pydantic import BaseModel
from .index import load_index, query
from .preprocess import clean
from .embed import embed
from .match import extract_skills, years_experience, composite_score

app = FastAPI(title="CV ↔ Offer Matcher")

cv_index,  cv_ids  = load_index("indexes/cv.idx")
job_index, job_ids = load_index("indexes/job.idx")

class Query(BaseModel):
    text: str
    top_k: int = 5

@app.post("/cv-to-job/")
def cv_to_job(q: Query):
    text = q.text
    vec  = embed([clean(text)]).astype("float32")
    emb_results = query(job_index, job_ids, vec, k=q.top_k*3)  # oversample → re-rank

    cv_sk  = extract_skills(text)
    cv_exp = years_experience(text)

    re_rank = []
    for jid, emb_sim in emb_results:
        job_text = open(f"data/jobs/{jid}.txt").read()
        js_sk    = extract_skills(job_text)
        js_exp   = years_experience(job_text)
        score    = composite_score(emb_sim, cv_sk, js_sk, cv_exp, js_exp)
        re_rank.append((jid, score))

    return sorted(re_rank, key=lambda x: x[1], reverse=True)[:q.top_k]

@app.post("/job-to-cv/")
def job_to_cv(q: Query):
    # identical logic with roles reversed
    ...
