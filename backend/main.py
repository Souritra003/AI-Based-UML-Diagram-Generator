"""Main FastAPI application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, RedirectResponse, PlainTextResponse
import os

from app.core.config import settings
from app.routes.diagram_routes import router as diagram_router


# Create FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="AI-Based Automated UML Diagram Generator",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create upload and output directories
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.OUTPUT_DIR, exist_ok=True)

# Include routers
app.include_router(diagram_router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to AI-Based UML Diagram Generator",
        "version": settings.PROJECT_VERSION,
        "docs": "/api/docs",
        "api_prefix": settings.API_PREFIX
    }


# helper endpoints to satisfy common browser requests
@app.get("/docs", include_in_schema=False)
async def docs_redirect():
    """Redirect from legacy /docs path to the configured docs URL."""
    # use settings.API_PREFIX in case it changes
    return RedirectResponse(url=f"{settings.API_PREFIX}/docs")


@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    """Return a no-content response for favicon requests to avoid 404 noise."""
    return PlainTextResponse("", status_code=204)


@app.get("/api/v1/status")
async def status():
    """Application status endpoint."""
    return {
        "status": "running",
        "project": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION,
        "debug": settings.DEBUG
    }


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal server error: {str(exc)}"}
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )
