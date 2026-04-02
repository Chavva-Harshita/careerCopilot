"""
Analyze router – exposes POST /api/analyze-resume
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.helpers.openai_helper import analyze_resume_text

router = APIRouter()


# ── Request schema ─────────────────────────────────────────────────────────────

class ResumeTextInput(BaseModel):
    """Request body: just the plain text of the resume."""
    text: str


# ── Endpoint ──────────────────────────────────────────────────────────────────

@router.post("/analyze-resume")
async def analyze_resume(body: ResumeTextInput):
    """
    Analyze resume text with OpenAI and return structured insights.

    - **text**: Plain text extracted from a resume (from /upload-resume)
    - **returns**: JSON with skills, strengths, and weaknesses lists
    """

    # Step 1 – Basic validation (also enforced inside the helper, but nice to catch early)
    if not body.text or not body.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Resume text cannot be empty. Please provide text to analyze.",
        )

    # Step 2 – Call OpenAI via the helper function
    try:
        result = analyze_resume_text(body.text)
    except ValueError as exc:
        # Bad input (e.g. blank text)
        raise HTTPException(status_code=400, detail=str(exc))
    except RuntimeError as exc:
        # API failure or JSON parse error
        raise HTTPException(status_code=502, detail=str(exc))

    # Step 3 – Return structured analysis
    return result
