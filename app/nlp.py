import re
from collections import defaultdict

try:
    import spacy
except Exception:
    spacy = None

try:
    from transformers import pipeline
except Exception:
    pipeline = None

SKILLS = {
    "python","java","c++","javascript","typescript","sql","mysql","postgresql",
    "mongodb","html","css","react","angular","node.js","express","flask","django",
    "fastapi","spring","git","github","docker","kubernetes","aws","azure","gcp",
    "machine learning","deep learning","nlp","computer vision","bert","transformers",
    "langchain","pandas","numpy","scikit-learn","tensorflow","pytorch","spacy",
    "power bi","tableau","spark","hadoop","linux","rest api","firebase"
}

ROLE_SKILLS = {
    "machine learning engineer": {"python","machine learning","deep learning","pandas","numpy","scikit-learn","pytorch","tensorflow","sql"},
    "data scientist": {"python","machine learning","pandas","numpy","scikit-learn","sql","statistics","power bi"},
    "ai engineer": {"python","machine learning","deep learning","nlp","pytorch","tensorflow","transformers","langchain"},
    "backend developer": {"python","java","sql","flask","django","fastapi","node.js","express","mongodb","rest api","git"},
    "frontend developer": {"javascript","typescript","react","angular","html","css","git"},
    "full stack developer": {"javascript","react","node.js","express","mongodb","sql","html","css","git"},
    "software engineer": {"java","python","sql","git","rest api","docker","javascript"},
    "data analyst": {"python","sql","pandas","power bi","tableau","excel"},
    "nlp engineer": {"python","nlp","bert","transformers","pytorch","tensorflow","spacy","machine learning"},
    "devops engineer": {"linux","docker","kubernetes","aws","git","python"}
}

def normalize(text):
    return re.sub(r"[^a-z0-9+#.\- ]+", " ", text.lower())

def extract_skills(text):
    t = normalize(text)
    found = set()
    # Domain-specific phrase rules provide deterministic skill entities.
    # spaCy EntityRuler can be layered into a trained NER pipeline later.
    for skill in SKILLS:
        if re.search(r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])", t):
            found.add(skill)
    return sorted(found)

def extract_experience_years(text):
    t = text.lower()
    patterns = [
        r"(\d+(?:\.\d+)?)\+?\s*(?:years|yrs)\s+(?:of\s+)?experience",
        r"(\d+(?:\.\d+)?)\+?\s*(?:years|yrs)"
    ]
    vals = []
    for p in patterns:
        vals += [float(x) for x in re.findall(p, t)]
    return max(vals) if vals else 0.0

def extract_education(text):
    t = text.lower()
    degrees = []
    mapping = {
        "phd": ["phd","doctorate"],
        "masters": ["m.tech","mtech","m.e","ms","master","mba","m.sc","msc"],
        "bachelors": ["b.tech","btech","b.e","be ","b.sc","bsc","bachelor"],
        "diploma": ["diploma"]
    }
    for label, terms in mapping.items():
        if any(term in t for term in terms):
            degrees.append(label)
    return degrees

def bert_similarity(text, job_description):
    # Uses a transformer embedding pipeline when available.
    # A lightweight lexical fallback keeps the app runnable offline.
    if not job_description.strip():
        return 0.0
    try:
        from sentence_transformers import SentenceTransformer, util
        model = SentenceTransformer("all-MiniLM-L6-v2")
        emb = model.encode([text[:6000], job_description[:6000]], convert_to_tensor=True)
        return float(util.cos_sim(emb[0], emb[1]).item() * 100)
    except Exception:
        a, b = set(normalize(text).split()), set(normalize(job_description).split())
        return (len(a & b) / max(1, len(b))) * 100

def analyze_resume(text, job_role, job_description="", required_experience=0):
    skills = set(extract_skills(text))
    target = ROLE_SKILLS.get(job_role.lower(), set())
    if job_description:
        target = target | set(extract_skills(job_description))
    skill_match = (len(skills & target) / max(1, len(target))) * 100

    exp = extract_experience_years(text)
    exp_score = 100 if required_experience <= 0 else min(100, (exp / required_experience) * 100)

    education = extract_education(text)
    edu_score = 100 if education else 40

    semantic = bert_similarity(text, job_description) if job_description else skill_match
    final = (skill_match * 0.70) + (exp_score * 0.20) + (edu_score * 0.10)

    return {
        "skills": sorted(skills),
        "matched_skills": sorted(skills & target),
        "missing_skills": sorted(target - skills),
        "experience_years": exp,
        "education": education,
        "skill_score": round(skill_match, 2),
        "experience_score": round(exp_score, 2),
        "education_score": round(edu_score, 2),
        "semantic_score": round(semantic, 2),
        "final_score": round(final, 2)
    }
