import pdfplumber
import torch
from docx import Document

RISK_KEYWORDS = {
    "termination": ["terminate", "termination", "end of contract", "end of agreement"],
    "liability": ["liability", "responsibility", "indemnify", "indemnification", "hold harmless"],
    "penalties": ["penalty", "fine", "breach", "penalties"],
    "confidentiality": ["confidential", "non-disclosure", "nda", "confidentiality"]
}

def extract_pdf_text(path: str) -> str:
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_docx_text(path: str) -> str:
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])

def classify_document(text, tokenizer, model, device="cpu") -> str:
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512)
    if device == "cuda":
        inputs = {k: v.to("cuda") for k, v in inputs.items()}
        model.to("cuda")
    with torch.no_grad():
        logits = model(**inputs)
    return "classified"  # placeholder, replace with label logic if needed

def find_risk_clauses(text, keywords):
    results = {}
    sentences = [s.strip() for line in text.split("\n") for s in line.split(".") if s.strip()]
    for clause, kws in keywords.items():
        found = [s for s in sentences if any(kw.lower() in s.lower() for kw in kws)]
        if found:
            results[clause] = found
    return results

def summarize_clause(clause_text, summarizer):
    out = summarizer(clause_text, max_length=100, min_length=30, do_sample=False)
    return out[0]["summary_text"]
