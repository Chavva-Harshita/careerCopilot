# CareerCopilot AI – Backend

A simple **FastAPI** backend that accepts PDF resume uploads, extracts the text with **PyPDF2**, and returns the content as JSON.

---

## Project Structure

```
backend/
├── main.py                  # FastAPI app & middleware
├── requirements.txt         # Python dependencies
└── app/
    ├── __init__.py
    └── routers/
        ├── __init__.py
        └── resume.py        # POST /api/upload-resume
```

---

## Quick Start

### 1 – Create & activate a virtual environment

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2 – Install dependencies

```bash
pip install -r requirements.txt
```

### 3 – Run the development server

```bash
uvicorn main:app --reload
```

The API will be available at **http://127.0.0.1:8000**

---

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Health check |
| POST | `/api/upload-resume` | Upload a PDF and get extracted text |

---

## Try it out

Open the interactive docs at **http://127.0.0.1:8000/docs** (Swagger UI) once the server is running.

### Example `curl` call

```bash
curl -X POST "http://127.0.0.1:8000/api/upload-resume" \
  -H "accept: application/json" \
  -F "file=@/path/to/your/resume.pdf"
```

### Example response

```json
{
  "filename": "resume.pdf",
  "pages": 2,
  "extracted_text": "John Doe\nSoftware Engineer\n..."
}
```
