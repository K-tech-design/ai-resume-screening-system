import pandas as pd
import os
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load data
#data = pd.read_csv("../Data/nlp_data.csv")
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
data_path = os.path.join(BASE_DIR, "Data", "resume_data.pkl")
data = pd.read_pickle(data_path)

# Load NLP model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create embeddings once
# data["resume_embedding"] = data["full_resume_text"].apply(lambda x: model.encode(x))
resume_embeddings = list(data["resume_embedding"])


# ----------------------------
# RULE BASED FUNCTIONS
# ----------------------------

def skill_match(resume_skills, job_skills):

    if pd.isna(resume_skills):
        return 0

    resume_list = [s.strip().lower() for s in resume_skills.split(",")]

    matches = sum(skill in resume_list for skill in job_skills)

    return matches / len(job_skills) if job_skills else 0


def domain_match(candidate_domain, job_domain):
    if pd.isna(candidate_domain):
        return 0

    return 1 if candidate_domain.strip().lower() == job_domain.strip().lower() else 0


def experience_match(candidate_exp, required_exp):

    if candidate_exp >= required_exp:
        return 1
    else:
        return candidate_exp / required_exp

def get_skill_match(resume_skills, job_skills):
    if pd.isna(resume_skills):
        return ""

    resume_list = [s.strip().lower() for s in resume_skills.split(",")]

    matches = [skill for skill in job_skills if skill in resume_list]

    return ",".join(matches)

# ----------------------------
# MAIN MATCH FUNCTION
# ----------------------------

def match_candidates(job_description, job_skills, domain, experience):
    
    df = data.copy()
    
    # Rule based score
    df["skill_score"] = df["technical_skills_raw"].apply(
        lambda x: skill_match(x, job_skills)
    )

    df["domain_score"] = df["primary_domain"].apply(
        lambda x: domain_match(x, domain)
    )

    df["experience_score"] = df["years_experience"].apply(
        lambda x: experience_match(x, experience)
    )

    df["matched_skills"] = df["technical_skills_raw"].apply(
        lambda x: get_skill_match(x, job_skills))

    df["fit_score"] = (
        0.5 * df["skill_score"]
        + 0.2 * df["domain_score"]
        + 0.3 * df["experience_score"]
    )

    # NLP Semantic score
    job_embedding = model.encode([job_description])

    similarity = cosine_similarity(resume_embeddings, job_embedding)

    df["semantic_score"] = similarity.flatten()

    # Final score
    df["final_score"] = (
        0.6 * df["fit_score"]
        + 0.4 * df["semantic_score"]
    )

    return df.sort_values("final_score", ascending=False)[
        ["candidate_name", "primary_role", "years_experience", "final_score","matched_skills"]
    ].head(10)