from fastapi import APIRouter, File, UploadFile, HTTPException, status, Request
from fastapi.responses import JSONResponse
import tempfile, os, logging
from app.utils import extract_pdf_text, extract_docx_text, classify_document, find_risk_clauses, summarize_clause, RISK_KEYWORDS

logger = logging.getLogger("uvicorn.error")    # I have doubt in this why it is using here...!
router = APIRouter()

@router.post("/analyze", status_code=200)
async def analyze(file: UploadFile = File(...), request: Request = None):
    # Get models from app.state
    MODEL = request.app.state.MODEL
    TOKENIZER = request.app.state.TOKENIZER
    SUMMARIZER = request.app.state.SUMMARIZER
    DEVICE = request.app.state.DEVICE

    if MODEL is None or SUMMARIZER is None:
        raise HTTPException(status_code=500, detail="Models are not loaded yet.")

    filename = file.filename
    _, ext = os.path.splitext(filename.lower())
    if ext not in (".pdf", ".docx"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Unsupported file type. Upload a PDF or DOCX.")

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
            temp_name = tmp.name
            tmp.write(await file.read())

        text = extract_pdf_text(temp_name) if ext == ".pdf" else extract_docx_text(temp_name)
        if not text.strip():
            raise HTTPException(status_code=422, detail="No extractable text found in document.")

        doc_type = classify_document(text, TOKENIZER, MODEL, DEVICE)
        risks = find_risk_clauses(text, RISK_KEYWORDS)

        summarized_risks = {}
        for clause_type, clauses in risks.items():
            clause_summaries = [summarize_clause(c, SUMMARIZER) for c in clauses]
            summarized_risks[clause_type] = {
                "clause_type": clause_type,
                "original_clauses": clauses,
                "summaries": clause_summaries
            }

        return JSONResponse(content={
            "file_name": filename,
            "document_type": doc_type,
            "clauses": summarized_risks
        })

    except HTTPException:
        raise
    except Exception as e:
        logger.exception("Processing failed: %s", e)
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
    finally:
        if os.path.exists(temp_name):
            os.remove(temp_name)
