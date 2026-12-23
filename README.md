
# AI Resume Analyzer API

## Project Overview

AI Resume Analyzer API is a FastAPI-based application that
compares candidate resumes with job descriptions using
Google Gemini 2.5 Flash.

The API accepts PDF/TXT resume uploads or directly submitted
resume text and generates a structured matching report.

## Features

- Resume PDF and TXT file upload
- Direct resume text input
- File type validation
- Maximum file size validation (5 MB)
- Resume text extraction using PyMuPDF
- AI-powered resume matching using Gemini
- Candidate name extraction
- Resume matching score (0-100)
- Matched skills identification
- Missing skills identification
- Matching reasoning
- Input and output token usage
- Estimated API cost
- API health monitoring
- Automatic Swagger documentation

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API framework |
| Google Gemini 2.5 Flash | Resume analysis |
| Pydantic | Data validation |
| PyMuPDF | PDF text extraction |
| Uvicorn | ASGI server |
| Python Dotenv | Environment configuration |

## Project Structure

```text
Analyzer API/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   └── analyze.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── analyzer.py
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   └── file_validator.py
│   │
│   └── schemas/
│       ├── __init__.py
│       └── response.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "Analyzer API"
```

### 2. Create virtual environment

```powershell
python -m venv .venv
```

### 3. Activate environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-2.5-flash
MAX_FILE_SIZE_MB=5
GEMINI_INPUT_COST_PER_1M=0.30
GEMINI_OUTPUT_COST_PER_1M=2.50
```

Never commit the `.env` file to GitHub.

The example pricing values are configurable estimates.
Verify the current Gemini API pricing before use.

## Run the Application

```powershell
uvicorn app.main:app --reload
```

Server URL:

http://127.0.0.1:8000

## API Endpoints

### 1. Health Check

**GET /health**

Checks whether the API is running.

Example response:

```json
{
  "status": "healthy",
  "service": "AI Resume Analyzer API"
}
```

### 2. Resume Analysis

**POST /analyze**

Accepts multipart/form-data.

Parameters:

| Parameter | Type | Required |
|---|---|---|
| job_description | String | Yes |
| file | PDF/TXT | No |
| resume_text | String | No |

Provide either a resume file or resume text.

Do not provide both.

### Example Response

```json
{
  "candidate_name": "John Smith",
  "score": 78,
  "matched_skills": [
    "Python",
    "SQL",
    "Machine Learning"
  ],
  "missing_skills": [
    "Docker",
    "Kubernetes"
  ],
  "reasoning": "The candidate demonstrates relevant Python and machine learning experience but lacks evidence of Docker and Kubernetes.",
  "token_usage": {
    "input_tokens": 1200,
    "output_tokens": 150,
    "total_tokens": 1350
  },
  "estimated_cost_usd": 0.000735
}
```

The example is illustrative, not an actual API result.

## File Validation

| Condition | HTTP Status |
|---|---|
| Unsupported file type | 415 |
| Empty uploaded file | 400 |
| File exceeds 5 MB | 413 |
| Invalid PDF | 400 |
| Scanned PDF without extractable text | 422 |
| Empty resume text | 400 |
| Missing resume input | 400 |

## API Documentation

FastAPI automatically generates Swagger documentation.

Open:

http://127.0.0.1:8000/docs

## Security

- Gemini API key is loaded from environment variables.
- API key is not included in API responses.
- `.env` is excluded from Git tracking.
- Provider exception details are not returned to clients.
- Resume content is submitted to Gemini for analysis.

## Token Usage and Cost

The API returns:

- Input tokens
- Output tokens
- Total tokens
- Estimated API cost in USD

Cost is calculated using configurable input and output
rates per one million tokens.

## Future Improvements

- OCR support for scanned resumes
- Authentication and authorization
- Automated API tests
- Batch resume analysis
- Database integration
- Improved matching evaluation and fairness auditing

## Author

Kalyana Sundar

## Project

AI Resume Analyzer API
