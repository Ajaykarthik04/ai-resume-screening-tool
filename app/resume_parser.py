import fitz
import re

def extract_text_from_pdf(path: str) -> str:
    doc = fitz.open(path)
    text = "\n".join(page.get_text() for page in doc)
    doc.close()
    return clean_text(text)

def clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def extract_email(text: str):
    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return match.group(0) if match else ""

def extract_name(text: str):
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    if not lines:
        return "Unknown Candidate"
    # Avoid using email/phone lines as the name.
    for line in lines[:8]:
        if "@" not in line and not re.search(r"\d{5,}", line) and len(line.split()) <= 5:
            return line
    return "Unknown Candidate"
