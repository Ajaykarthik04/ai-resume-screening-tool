# TalentIQ — AI-Powered Resume Screening & CV Shortlisting

## Project objective
A recruiter-facing Flask application that turns a batch of PDF resumes into an explainable candidate review queue. It combines document parsing, NLP/skill extraction, semantic similarity, and a configurable weighted scoring model.

## Core workflow
PDF resumes
→ PyMuPDF text extraction
→ resume field extraction
→ domain-specific skill/NLP processing
→ job-role + job-description matching
→ experience/education signals
→ transparent weighted score
→ ranked review queue
→ candidate detail/evidence
→ optional SMTP notification
→ CSV export

## Scoring
Final Score = 70% Skill Alignment + 20% Experience + 10% Education

Semantic similarity is displayed as an additional contextual signal. It is intentionally not silently substituted into the documented weighted formula.

## Features
- Modern recruiter dashboard
- Multiple PDF upload with drag-and-drop UI
- Role selection and job-description input
- Configurable experience requirement
- Configurable shortlist threshold
- Batch candidate ranking
- Candidate score cards
- Matched and missing skill chips
- Experience and education extraction
- Semantic matching hook using sentence-transformers when installed
- Candidate detail page with explainability
- CSV export
- SMTP status notification
- Health endpoint
- Human-review messaging and transparent scoring

## Run
```bash
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```
Open http://127.0.0.1:5000

## Optional semantic model
For actual transformer embeddings:
```bash
pip install sentence-transformers
```
The application automatically attempts to use `all-MiniLM-L6-v2` when available and falls back to lexical similarity when it is not.

## Interview explanation
### Why PyMuPDF?
PDFs are the common resume format; extracting text first creates a normalized representation for downstream NLP.

### Why spaCy?
spaCy provides tokenization and NER pipeline components, and its EntityRuler can add domain-specific phrase rules. A production version can train custom labels such as SKILL, DEGREE, COMPANY and EXPERIENCE.

### Why BERT/transformer similarity?
Keyword matching can miss contextual similarity. Transformer embeddings provide an additional semantic signal between the resume and job description.

### Why a weighted scoring model?
Recruiters need an interpretable score. The 70/20/10 weights make the contribution of each factor explicit rather than hiding the decision inside a black-box model.

## Production roadmap
1. Store candidates and jobs in PostgreSQL.
2. Add recruiter authentication/RBAC.
3. Train a custom spaCy NER model on annotated resumes.
4. Add OCR for scanned PDFs.
5. Add evaluation set and precision/recall/F1 reporting.
6. Add model/version tracking and audit logs.
7. Add fairness and bias monitoring.
8. Add configurable role-specific weights.
9. Add interview scheduling and ATS integrations.
10. Keep a human review checkpoint before employment decisions.

## Important reporting note
Do not claim 95% accuracy, 80% speed improvement, or other quantitative outcomes unless they have been measured on a documented evaluation/benchmark dataset. The application is a working prototype; benchmark metrics should be generated from actual experiments.
