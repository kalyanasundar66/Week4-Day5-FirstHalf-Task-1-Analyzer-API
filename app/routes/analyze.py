
from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.schemas.response import AnalyzeResponse
from app.services.analyzer import analyze_resume as run_analysis

from app.utils.file_validator import (
    validate_file,
    extract_resume_text,
    validate_resume_text
)


router = APIRouter()


@router.post(
    "/analyze",
    response_model=AnalyzeResponse,
    summary="Analyze Resume",
    description="Compare a resume against a job description using Gemini AI."
)

def analyze(
    job_description: str = Form(
        ...,
        examples=[
            "Python Developer: Python, FastAPI, SQL, Git, Docker."
        ]
    ),
    file: UploadFile | None = File(None),
    resume_text: str | None = Form(
        None,
        description="Paste resume text here, or upload a file (not both)."
    )
):

    """
    Analyze an uploaded resume or directly submitted resume text.
    """

    # Validate job description
    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    # Ensure only one resume input is provided
    if file is not None and resume_text and resume_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Provide either a resume file or resume text, not both."
        )

    # Process uploaded resume
    if file is not None:

        content = file.file.read()

        validate_file(
            file.filename or "",
            content
        )

        extracted_text = extract_resume_text(
            file.filename or "",
            content
        )

    # Process directly submitted text
    elif resume_text is not None:

        extracted_text = validate_resume_text(
            resume_text
        )

    else:

        raise HTTPException(
            status_code=400,
            detail="Provide a resume file or resume text."
        )

    # Call Gemini analyzer
    result = run_analysis(
        extracted_text,
        job_description.strip()
    )

    return result
