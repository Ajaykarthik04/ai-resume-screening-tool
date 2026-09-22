import csv
import io
import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, Response
from werkzeug.utils import secure_filename
from .resume_parser import extract_text_from_pdf, extract_email, extract_name
from .nlp import analyze_resume
from .emailer import send_candidate_email

main = Blueprint("main", __name__)
ALLOWED = {"pdf"}
LAST_RESULTS = []

def allowed(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED

@main.route("/", methods=["GET", "POST"])
def index():
    global LAST_RESULTS
    if request.method == "POST":
        role = request.form.get("job_role", "Machine Learning Engineer")
        jd = request.form.get("job_description", "")
        threshold = float(request.form.get("threshold", 70))
        required_experience = float(request.form.get("required_experience", 0))
        files = request.files.getlist("resumes")

        results = []
        upload_folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), "uploads")
        os.makedirs(upload_folder, exist_ok=True)

        for file in files:
            if not file or not file.filename or not allowed(file.filename):
                continue
            filename = secure_filename(file.filename)
            path = os.path.join(upload_folder, filename)
            file.save(path)
            text = extract_text_from_pdf(path)
            analysis = analyze_resume(text, role, jd, required_experience)
            email = extract_email(text)
            name = extract_name(text)
            status = "Shortlisted" if analysis["final_score"] >= threshold else "Review"
            results.append({
                "id": len(results) + 1,
                "filename": filename,
                "name": name,
                "email": email,
                "status": status,
                "role": role,
                **analysis
            })

        results.sort(key=lambda x: x["final_score"], reverse=True)
        for i, r in enumerate(results, 1):
            r["rank"] = i

        LAST_RESULTS = results
        return render_template(
            "results.html",
            results=results,
            role=role,
            threshold=threshold,
            required_experience=required_experience,
            jd=jd
        )

    return render_template("index.html")

@main.route("/candidate/<int:rank>")
def candidate(rank):
    result = next((r for r in LAST_RESULTS if r.get("rank") == rank), None)
    if not result:
        flash("Candidate result not found. Run a screening batch first.", "error")
        return redirect(url_for("main.index"))
    return render_template("candidate.html", r=result)

@main.route("/email", methods=["POST"])
def email_candidate():
    ok, msg = send_candidate_email(
        request.form.get("email"),
        request.form.get("name", "Candidate"),
        float(request.form.get("score", 0)),
        request.form.get("status", "Reviewed")
    )
    flash(msg, "success" if ok else "error")
    return redirect(url_for("main.candidate", rank=request.form.get("rank", 1)))

@main.route("/export.csv")
def export_csv():
    if not LAST_RESULTS:
        flash("No screening results available to export.", "error")
        return redirect(url_for("main.index"))

    output = io.StringIO()
    fields = [
        "rank", "name", "email", "filename", "status", "final_score",
        "skill_score", "experience_score", "education_score", "semantic_score",
        "experience_years", "matched_skills", "missing_skills"
    ]
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    for r in LAST_RESULTS:
        row = dict(r)
        row["matched_skills"] = ", ".join(r.get("matched_skills", []))
        row["missing_skills"] = ", ".join(r.get("missing_skills", []))
        writer.writerow({k: row.get(k, "") for k in fields})

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=screening_results.csv"}
    )

@main.route("/health")
def health():
    return {"status": "ok", "service": "AI Resume Screening Platform"}
