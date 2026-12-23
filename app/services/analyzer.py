
import os
import logging

from dotenv import load_dotenv
from fastapi import HTTPException
from google import genai
from google.genai import types

from app.schemas.response import GeminiAnalysis


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Load environment variables
load_dotenv()


# Gemini configuration
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)

INPUT_COST_PER_1M = float(
    os.getenv(
        "GEMINI_INPUT_COST_PER_1M",
        "0.30"
    )
)

OUTPUT_COST_PER_1M = float(
    os.getenv(
        "GEMINI_OUTPUT_COST_PER_1M",
        "2.50"
    )
)


def analyze_resume(
    resume_text: str,
    job_description: str
) -> dict:
    """
    Compare resume with job description using Gemini.

    Returns:
        Structured analysis, token usage and estimated cost.
    """

    # Check API key
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="Gemini API key is not configured."
        )

    # Create analysis prompt
    prompt = f"""
You are an expert technical recruiter.

Analyze the candidate resume against the job description.

CANDIDATE RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Return the following structured information:

1. candidate_name:
   Extract the candidate's name.
   If unavailable, return "Not identified".

2. score:
   Give an integer matching score between 0 and 100.

3. matched_skills:
   List skills from the resume that match the job requirements.

4. missing_skills:
   List important job-related skills not demonstrated
   in the resume.

5. reasoning:
   Explain the matching score with evidence.

IMPORTANT RULES:
- Do not invent candidate skills or experience.
- Evaluate only job-related qualifications.
- Do not use protected personal characteristics.
- Be consistent and objective.
"""

    try:

        # Initialize Gemini client
        client = genai.Client(
            api_key=api_key
        )

        logger.info(
            "Sending resume analysis request to Gemini."
        )

        # Generate structured response
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0,
                response_mime_type="application/json",
                response_schema=GeminiAnalysis
            )
        )

        # Check response
        if not response.text:
            raise ValueError(
                "Empty response received from Gemini."
            )

        # Validate Gemini JSON response
        result = GeminiAnalysis.model_validate_json(
            response.text
        )

        # Extract token usage
        usage = response.usage_metadata

        input_tokens = (
            getattr(
                usage,
                "prompt_token_count",
                0
            ) or 0
        )

        output_tokens = (
            getattr(
                usage,
                "candidates_token_count",
                0
            ) or 0
        )

        # Include Gemini thinking tokens
        # in billable output tokens.
        thinking_tokens = (
            getattr(
                usage,
                "thoughts_token_count",
                0
            ) or 0
        )

        output_tokens += thinking_tokens

        total_tokens = (
            getattr(
                usage,
                "total_token_count",
                0
            )
            or input_tokens + output_tokens
        )

        # Calculate estimated API cost
        estimated_cost = (
            (
                input_tokens * INPUT_COST_PER_1M
            )
            +
            (
                output_tokens * OUTPUT_COST_PER_1M
            )
        ) / 1_000_000

        # Prepare API response
        analysis_result = {
            **result.model_dump(),

            "token_usage": {
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "total_tokens": total_tokens
            },

            "estimated_cost_usd": round(
                estimated_cost,
                8
            )
        }

        logger.info(
            "Resume analysis completed successfully."
        )

        return analysis_result

    except HTTPException:
        raise

    except Exception as exc:

        # Log safe diagnostic information.
        # Never log API keys or full provider exceptions.
        logger.error(
            "Gemini error type: %s",
            type(exc).__name__
        )

        logger.error(
            "Gemini error code: %s",
            getattr(exc, "code", "N/A")
        )

        logger.error(
            "Gemini error status: %s",
            getattr(exc, "status", "N/A")
        )

        raise HTTPException(
            status_code=502,
            detail=(
                "Resume analysis failed. "
                "Check server diagnostics."
            )
        ) from None
