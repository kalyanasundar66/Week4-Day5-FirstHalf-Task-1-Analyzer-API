# AI Resume Analyzer API

An AI-powered Resume Analyzer API built using **Python, FastAPI, and Google Gemini**. The application compares candidate resumes against job descriptions and returns structured analysis, including candidate name, matching score, matched skills, missing skills, reasoning, token usage, and estimated API cost.

---

## 1. Project Overview

The AI Resume Analyzer API automates the initial resume-matching process.

Users can either:
- Upload a resume in PDF or TXT format.
- Paste resume text directly into the API.

The user also provides a job description. The application extracts or accepts the resume content, sends it to Google Gemini for analysis, and returns a structured JSON response.

### Key Features

- PDF and TXT resume uploads.
- Direct resume text input.
- Job description submission.
- File type and file size validation.
- PDF text extraction using PyMuPDF.
- AI-powered resume matching using Google Gemini.
- Candidate name extraction.
- Resume matching score (0–100).
- Matched skills identification.
- Missing skills identification.
- Matching reasoning.
- Input and output token tracking.
- Total token consumption.
- Estimated API cost in USD.
- Structured response validation using Pydantic.
- Health check endpoint.
- Interactive Swagger API documentation.
- Environment-based API key management.
- Clear HTTP error responses.

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API framework |
| Google Gemini API | AI-powered resume analysis |
| Pydantic | Structured response validation |
| PyMuPDF | PDF text extraction |
| Uvicorn | ASGI application server |
| python-dotenv | Environment variable management |
| python-multipart | Multipart file upload support |

**Configured Gemini model:** `gemini-3.5-flash-lite`

---

## 3. Project Structure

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
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── response.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── analyzer.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── file_validator.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `app/main.py` | Initializes FastAPI and registers API routes |
| `app/routes/analyze.py` | Handles POST `/analyze` requests |
| `app/schemas/response.py` | Defines structured Pydantic response schemas |
| `app/services/analyzer.py` | Integrates Gemini, processes analysis, and calculates token usage and cost |
| `app/utils/file_validator.py` | Validates uploaded files and extracts resume text |
| `.env` | Stores private API configuration |
| `.env.example` | Provides example environment configuration |
| `requirements.txt` | Lists Python dependencies |
| `.gitignore` | Excludes sensitive and unnecessary files |

---

## 4. Installation and Setup

### Step 1: Clone the GitHub Repository

```powershell
git clone https://github.com/kalyanasundar66/Week4-Day5-FirstHalf-Task-1-Analyzer-API.git

cd Week4-Day5-FirstHalf-Task-1-Analyzer-API
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Verify Dependencies

```powershell
python -c "import fastapi, uvicorn, google.genai, dotenv, pymupdf; print('All dependencies installed successfully!')"
```

Expected output:

```text
All dependencies installed successfully!
```

---

## 5. Environment Configuration

Create a `.env` file in the project root directory.

```env
GEMINI_API_KEY=your_actual_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
MAX_FILE_SIZE_MB=5

GEMINI_INPUT_COST_PER_1M=0.30
GEMINI_OUTPUT_COST_PER_1M=2.50
```

Obtain your Gemini API key from:

https://aistudio.google.com/apikey

### Verify Environment Configuration

```powershell
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API key loaded:', bool(os.getenv('GEMINI_API_KEY'))); print('Model:', os.getenv('GEMINI_MODEL'))"
```

Expected output:

```text
API key loaded: True
Model: gemini-3.5-flash-lite
```

### Security

- Never hardcode API keys in Python source files.
- Never upload `.env` to GitHub.
- Keep `.env` listed in `.gitignore`.
- Use `.env.example` with placeholder credentials.
- Never expose API keys in API responses or application logs.
- Do not share private credentials in screenshots or GitHub commits.

**Pricing note:** The configured input and output rates are estimates used by the application. Verify the current official pricing for the selected Gemini model before relying on the reported cost.

---

## 6. Running the Application

Start the FastAPI development server:

```powershell
uvicorn app.main:app --reload
```

Expected terminal output:

```text
INFO: Uvicorn running on http://127.0.0.1:8000
INFO: Application startup complete.
```

### Application URLs

| Endpoint | URL |
|---|---|
| Root | http://127.0.0.1:8000/ |
| Health Check | http://127.0.0.1:8000/health |
| Swagger Documentation | http://127.0.0.1:8000/docs |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |

---

## 7. API Endpoints

### 7.1 GET `/health`

Checks whether the application is running.

**Request:**

```http
GET /health
```

**Expected HTTP Status:** `200 OK`

**Response:**

```json
{
  "status": "healthy",
  "service": "AI Resume Analyzer API"
}
```

### 7.2 POST `/analyze`

Compares a candidate resume against a supplied job description using Google Gemini.

**Request:**

```http
POST /analyze
```

**Content-Type:**

```text
multipart/form-data
```

### Request Parameters

| Parameter | Type | Required | Description |
|---|---|---|---|
| `job_description` | String | Yes | Target job description |
| `file` | PDF/TXT | No | Uploaded resume file |
| `resume_text` | String | No | Direct resume text input |

**Important:** Provide either `file` or `resume_text`, not both.

### Example Job Description

```text
Python Developer

Requirements:

- Python programming
- FastAPI
- SQL
- Git
- Docker
- REST API development
- Problem-solving skills
```

### Example Successful Response

**HTTP Status:** `200 OK`

```json
{
  "candidate_name": "KALYANA SUNDAR B",
  "score": 100,
  "matched_skills": [
    "Python",
    "FastAPI",
    "SQL",
    "Git",
    "Docker"
  ],
  "missing_skills": [],
  "reasoning": "The candidate's resume explicitly lists all the required technologies in the job description: Python, FastAPI, SQL (specifically mentioning MySQL and SQLite), Git, and Docker. The candidate also has practical deployment experience using FastAPI and Docker in multiple projects, making this a 100 percent match for the requested skill set.",
  "token_usage": {
    "input_tokens": 1889,
    "output_tokens": 144,
    "total_tokens": 2033
  },
  "estimated_cost_usd": 0.0009267
}
```

*This is the recorded successful API demonstration. Actual analysis results depend on the resume and job description provided.*

---

## 8. File Validation and Error Handling

The API validates uploaded files before sending resume content to Gemini.

### Validation Rules

- Only PDF and TXT files are supported.
- Default maximum file size is 5 MB.
- Empty files are rejected.
- Invalid PDF files are rejected.
- PDFs without extractable text are rejected.
- Empty resume text is rejected.
- Both file and resume text cannot be supplied together.
- Empty job descriptions are rejected.

### HTTP Error Responses

| Test Condition | HTTP Status | Description |
|---|---:|---|
| Unsupported file type | 415 | Only PDF or TXT allowed |
| Empty uploaded file | 400 | Uploaded file is empty |
| File exceeds 5 MB | 413 | Content Too Large |
| Invalid PDF | 400 | Invalid PDF file |
| Scanned PDF without extractable text | 422 | OCR required |
| Empty resume text | 400 | Resume text cannot be empty |
| Missing resume input | 400 | Resume input required |
| Both file and text provided | 400 | Only one input allowed |
| Empty job description | 400 | Job description cannot be empty |

---

## 9. Token Usage and Estimated Cost

The API reports token consumption and estimated Gemini API cost.

### Token Usage

- **Input tokens:** Tokens sent to Gemini.
- **Output tokens:** Tokens generated by Gemini.
- **Total tokens:** Total token usage reported by the API.

### Cost Calculation

```text
Estimated Cost =

(Input Tokens × Input Price per 1M Tokens
+
Output Tokens × Output Price per 1M Tokens)
/
1,000,000
```

The application uses configurable pricing rates from `.env`.

### Latest Successful API Demonstration

| Metric | Actual Result |
|---|---:|
| Input Tokens | 1,889 |
| Output Tokens | 144 |
| Total Tokens | 2,033 |
| Estimated Cost | $0.0009267 |
| HTTP Status | 200 OK |
| Gemini Model | gemini-3.5-flash-lite |

The cost is an application estimate based on the configured pricing rates, not a billing statement.

---

## 10. Testing and Verification

Testing was performed using the interactive FastAPI Swagger UI.

**Swagger URL:**

http://127.0.0.1:8000/docs

### Test 1: Application Startup

Command:

```powershell
uvicorn app.main:app --reload
```

Expected:

```text
Application startup complete.
```

**Result: PASSED**

### Test 2: Health Check

Request:

```http
GET /health
```

Expected:

```json
{
  "status": "healthy",
  "service": "AI Resume Analyzer API"
}
```

HTTP Status: `200 OK`

**Result: PASSED**

### Test 3: Swagger Documentation

Opened:

```text
http://127.0.0.1:8000/docs
```

Verified:

- POST `/analyze`
- GET `/health`
- Request body parameters
- Response schemas

**Result: PASSED**

### Test 4: Successful PDF Resume Analysis

Input:

- Resume: PDF file
- Job description: Python Developer requirements
- Resume text: Not provided

Expected:

```text
HTTP 200 OK
```

Verified response:

- Candidate name
- Matching score
- Matched skills
- Missing skills
- Reasoning
- Token usage
- Estimated API cost

**Result: PASSED**

### Test 5: Direct Resume Text Input

Input:

```text
John Smith
Python Developer
Skills: Python, FastAPI, SQL, Git.
Experience: 2 years.
```

Job description: Python Developer requirements.

Expected:

```text
HTTP 200 OK
```

The recorded test returned a structured response with:

- Candidate name: John Smith
- Score: 60
- Matched skills: Python, FastAPI, SQL, Git
- Missing skills: REST API development, GitHub, basic machine learning knowledge, problem-solving skills
- Token usage: 234 input, 174 output, 408 total
- Estimated cost: $0.0005052

**Result: PASSED**

### Test 6: Oversized File Validation

Test file:

```text
oversized.txt
```

File size: 6,000,000 bytes.

Expected:

```text
HTTP 413 Content Too Large
```

Actual response:

```json
{
  "detail": "File exceeds the 5 MB limit."
}
```

**Result: PASSED**

### Test 7: Scanned PDF Validation

Test file:

```text
empty_resume.pdf
```

Expected:

```text
HTTP 422 Unprocessable Content
```

Actual response:

```json
{
  "detail": "No readable text found. Scanned PDFs require OCR."
}
```

**Result: PASSED**

### Test 8: Zero-Byte PDF Validation

Test file:

```text
zero_byte_resume.pdf
```

Expected:

```text
HTTP 400 Bad Request
```

Actual response:

```json
{
  "detail": "Uploaded resume file is empty."
}
```

**Result: PASSED**

### Test 9: Unsupported File Type

Test file:

```text
vlc-3.0.24-win64.exe
```

Expected:

```text
HTTP 415 Unsupported Media Type
```

Actual response:

```json
{
  "detail": "Unsupported file type. Upload PDF or TXT only."
}
```

**Result: PASSED**

---

## 11. Testing Summary

| Test Case | Expected Status | Result |
|---|---:|---|
| Application startup | Successful | PASSED |
| GET `/health` | 200 | PASSED |
| Swagger documentation | Accessible | PASSED |
| PDF resume analysis | 200 | PASSED |
| Direct resume text analysis | 200 | PASSED |
| Oversized file | 413 | PASSED |
| Scanned PDF | 422 | PASSED |
| Zero-byte PDF | 400 | PASSED |
| Unsupported file type | 415 | PASSED |

The successful tests demonstrate the core API functionality, structured analysis response, token reporting, and file-validation behaviour.

---

## 12. Security Considerations

- API key loaded from environment variables.
- API key not hardcoded in source code.
- `.env` excluded from Git tracking.
- API key not returned in JSON responses.
- API key not deliberately logged.
- Provider exception details hidden from API clients.
- Resume files validated before analysis.

Resume content is transmitted to Google Gemini for processing. Only upload resumes that you are authorized to process.

---

## 13. Future Improvements

- OCR support for scanned resumes.
- Automated unit and integration tests.
- API authentication and authorization.
- Batch resume analysis.
- Database integration.
- More comprehensive matching evaluation.
- Evidence-based scoring.
- Fairness and consistency auditing.
- Improved monitoring and error reporting.

---

## 14. Author

**Kalyana Sundar**

GitHub Profile:

https://github.com/kalyanasundar66

### GitHub Repository

https://github.com/kalyanasundar66/Week4-Day5-FirstHalf-Task-1-Analyzer-API

---

## 15. Conclusion

The AI Resume Analyzer API demonstrates the integration of FastAPI with Google Gemini to automate resume and job description matching.

The application supports PDF and TXT resume processing, direct text input, structured AI-generated analysis, file validation, token usage tracking, and estimated API cost reporting.

The API was successfully demonstrated through Swagger UI, including successful resume analysis requests and file-validation error scenarios.

**Project:** Task 1 – Analyzer API

**Status:** Core implementation and documented API tests completed.