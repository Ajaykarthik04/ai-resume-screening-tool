# TalentIQ — AI-Powered Resume Screening & CV Shortlisting Tool

> An intelligent recruitment assistant that analyzes resumes against job requirements, extracts candidate information, scores candidates using configurable criteria, and helps recruiters prioritize applicants efficiently.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![NLP](https://img.shields.io/badge/NLP-spaCy%20%7C%20Transformers-orange)
![Machine Learning](https://img.shields.io/badge/ML-scikit--learn-red)
![PDF](https://img.shields.io/badge/PDF-PyMuPDF-green)
![Status](https://img.shields.io/badge/Status-Active-success)

---

## 📌 Overview

TalentIQ is an AI-assisted resume screening and candidate shortlisting platform designed to reduce the time required for initial resume evaluation.

Recruiters can:

- Upload multiple candidate resumes in PDF format
- Select a target job role
- Provide a custom job description
- Configure minimum experience requirements
- Define a shortlist score threshold
- Automatically extract candidate information
- Identify relevant skills
- Compare candidates with job requirements
- Calculate candidate scores
- Rank candidates based on their scores
- View matched and missing skills
- Review individual candidate profiles
- Export screening results as CSV
- Send candidate notifications through SMTP

The system is designed as a **decision-support tool**. Final hiring decisions remain with human recruiters.

---

## 🎯 Problem Statement

Recruiters may need to manually review a large number of resumes for a single job opening.

Traditional screening can involve:

- Reading resumes individually
- Identifying relevant technical skills
- Checking experience
- Verifying educational qualifications
- Comparing candidates against job requirements
- Maintaining candidate rankings manually
- Sending candidate communications

This process can become repetitive and time-consuming.

TalentIQ automates the initial screening stage by converting resumes into structured candidate information and applying a transparent scoring methodology.

---

## 💡 Solution

The application follows this workflow:

```text
                    ┌──────────────────────┐
                    │   Recruiter Input     │
                    │                      │
                    │ • Job Role           │
                    │ • Job Description    │
                    │ • Experience         │
                    │ • Score Threshold    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Resume Upload      │
                    │    Multiple PDFs     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     PyMuPDF          │
                    │  PDF Text Extraction │
                    └──────────┬───────────┘
                               │
                               ▼
              ┌────────────────────────────────┐
              │        NLP Processing          │
              │                                │
              │ • Candidate Name               │
              │ • Email                        │
              │ • Skills                       │
              │ • Experience                   │
              │ • Education                    │
              └───────────────┬────────────────┘
                              │
                              ▼
                    ┌──────────────────────┐
                    │ Job Matching Engine  │
                    │                      │
                    │ • Skill Matching     │
                    │ • Experience         │
                    │ • Education          │
                    │ • Semantic Signal    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Candidate Scoring    │
                    │                      │
                    │ Skills      → 70%    │
                    │ Experience → 20%    │
                    │ Education  → 10%    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Ranking & Shortlist  │
                    │                      │
                    │ • Shortlisted        │
                    │ • Review             │
                    └──────────┬───────────┘
                               │
                 ┌─────────────┴──────────────┐
                 ▼                            ▼
       ┌───────────────────┐        ┌──────────────────┐
       │ Candidate Details │        │   CSV Export     │
       │                   │        │                  │
       │ Matched Skills    │        │ Screening Data   │
       │ Missing Skills    │        │ Candidate Scores │
       │ Score Breakdown   │        │ Rankings         │
       └───────────────────┘        └──────────────────┘
