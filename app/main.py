
from fastapi import FastAPI

from app.routes.analyze import router as analyze_router


# Initialize FastAPI application
app = FastAPI(
    title="AI Resume Analyzer API",
    description=(
        "An AI-powered Resume Analyzer API that compares "
        "candidate resumes with job descriptions using "
        "Google Gemini 2.5 Flash."
    ),
    version="1.0.0"
)


# Register API routes
app.include_router(
    analyze_router,
    tags=["Resume Analysis"]
)


# Health check endpoint
@app.get(
    "/health",
    tags=["Health"],
    summary="Check API health"
)
def health():
    return {
        "status": "healthy",
        "service": "AI Resume Analyzer API"
    }


# Root endpoint
@app.get(
    "/",
    include_in_schema=False
)
def root():
    return {
        "message": "Welcome to AI Resume Analyzer API",
        "documentation": "/docs",
        "health": "/health"
    }
