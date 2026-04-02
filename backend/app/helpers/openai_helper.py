"""
Helper module for OpenAI API calls.
Keeps the AI logic separate from the router so it's easy to swap later.
"""

import json
import os
from openai import OpenAI

# ── Prompt ────────────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are an expert career coach and resume analyst.
Analyze the provided resume text and return ONLY a valid JSON object — no markdown,
no extra text, nothing outside the JSON.

The JSON must have exactly these three keys:
  "skills"     – a list of technical and soft skills found in the resume
  "strengths"  – a list of candidates' notable strengths
  "weaknesses" – a list of areas where the candidate could improve

Example format:
{
  "skills": ["Python", "Project management"],
  "strengths": ["Clear communication", "Leadership experience"],
  "weaknesses": ["Limited cloud experience", "No formal certifications"]
}"""


def get_openai_client() -> OpenAI:
    """
    Create the OpenAI client on first use.
    This way the server starts fine even before the API key is set,
    and only fails at request time with a clear error message.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your-openai-api-key-here":
        raise RuntimeError(
            "OPENAI_API_KEY is not set. "
            "Create a .env file in the backend folder and add your key. "
            "See .env.example for the format."
        )
    return OpenAI(api_key=api_key)


def analyze_resume_text(resume_text: str) -> dict:
    """
    Send resume_text to OpenAI and return structured analysis.

    Returns a dict with keys: skills, strengths, weaknesses
    Raises ValueError on bad input, RuntimeError on API / parse failure.
    """

    # Step 1 – Guard against empty input
    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text is empty. Please provide some content to analyze.")

    # Step 2 – Get the OpenAI client (validates API key)
    client = get_openai_client()

    # Step 3 – Call the OpenAI Chat Completions API
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",           # fast and cost-effective
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user",   "content": f"Resume:\n{resume_text}"},
            ],
            temperature=0.3,               # lower = more consistent/structured output
            max_tokens=800,
            response_format={"type": "json_object"},  # force JSON output
        )
    except RuntimeError:
        raise  # re-raise our own errors (e.g. missing API key)
    except Exception as exc:
        raise RuntimeError(f"OpenAI API call failed: {exc}") from exc

    # Step 4 – Parse the response JSON
    raw = response.choices[0].message.content or ""
    try:
        result = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"OpenAI returned invalid JSON: {raw}") from exc

    # Step 5 – Validate expected keys are present
    for key in ("skills", "strengths", "weaknesses"):
        if key not in result:
            result[key] = []   # fill any missing keys with an empty list

    return {
        "skills":     result["skills"],
        "strengths":  result["strengths"],
        "weaknesses": result["weaknesses"],
    }
