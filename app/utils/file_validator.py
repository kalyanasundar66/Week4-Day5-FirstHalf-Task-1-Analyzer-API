
import os
from pathlib import Path

import pymupdf
from fastapi import HTTPException
from dotenv import load_dotenv


load_dotenv()

MAX_FILE_SIZE_MB = int(
    os.getenv("MAX_FILE_SIZE_MB", "5")
)

MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

ALLOWED_EXTENSIONS = {".pdf", ".txt"}


def validate_file(filename: str, content: bytes) -> None:
    """
    Validate resume file extension and size.
    """

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=415,
            detail="Unsupported file type. Upload PDF or TXT only."
        )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded resume file is empty."
        )

    if len(content) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"File exceeds the {MAX_FILE_SIZE_MB} MB limit."
        )

    if extension == ".pdf" and not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )


def extract_resume_text(filename: str, content: bytes) -> str:
    """
    Extract text from PDF or TXT resume.
    """

    extension = Path(filename).suffix.lower()

    try:

        if extension == ".pdf":

            with pymupdf.open(
                stream=content,
                filetype="pdf"
            ) as document:

                text = "\n".join(
                    page.get_text()
                    for page in document
                )

        elif extension == ".txt":

            text = content.decode("utf-8-sig")

        else:

            raise HTTPException(
                status_code=415,
                detail="Only PDF and TXT files are supported."
            )

    except HTTPException:
        raise

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Unable to read the resume. Check the file format."
        )

    text = " ".join(text.split())

    if not text:

        raise HTTPException(
            status_code=422,
            detail="No readable text found. Scanned PDFs require OCR."
        )

    return text


def validate_resume_text(text: str) -> str:
    """
    Validate directly submitted resume text.
    """

    if not text or not text.strip():

        raise HTTPException(
            status_code=400,
            detail="Resume text cannot be empty."
        )

    text = text.strip()

    if len(text.encode("utf-8")) > MAX_FILE_SIZE_BYTES:

        raise HTTPException(
            status_code=413,
            detail=f"Resume text exceeds the {MAX_FILE_SIZE_MB} MB limit."
        )

    return text
