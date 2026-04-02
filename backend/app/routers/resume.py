"""
Resume router – handles /upload-resume endpoint
"""

from fastapi import APIRouter, File, HTTPException, UploadFile
import PyPDF2
import io

router = APIRouter()


@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    """
    Upload a PDF resume and extract its text content.

    - **file**: A PDF file uploaded via multipart/form-data
    - **returns**: JSON with the extracted text and some metadata
    """

    # ── 1. Validate file type ──────────────────────────────────────────────
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type '{file.content_type}'. Only PDF files are accepted.",
        )

    # ── 2. Read the uploaded bytes ─────────────────────────────────────────
    contents = await file.read()

    # ── 3. Extract text with PyPDF2 ────────────────────────────────────────
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(contents))

        extracted_pages: list[str] = []
        for page in pdf_reader.pages:
            text = page.extract_text()
            if text:                       # some pages may have no selectable text
                extracted_pages.append(text)

        full_text = "\n".join(extracted_pages).strip()

    except Exception as exc:
        raise HTTPException(
            status_code=422,
            detail=f"Could not parse PDF: {exc}",
        )

    # ── 4. Return results ──────────────────────────────────────────────────
    if not full_text:
        return {
            "filename": file.filename,
            "pages": len(pdf_reader.pages),
            "extracted_text": "",
            "warning": "No selectable text found. The PDF may contain only scanned images.",
        }

    return {
        "filename": file.filename,
        "pages": len(pdf_reader.pages),
        "extracted_text": full_text,
    }
