"""Main FastAPI Application"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging

from app.api.routes import router
from app.config.settings import settings
from app.observability.logging_config import configure_logging
from app.utils.logger import logger


# Configure logging
configure_logging()

# Create FastAPI app
app = FastAPI(
    title="DevOps Copilot RAG",
    description="An AI-powered assistant for DevOps, Infrastructure, and Kubernetes troubleshooting",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router)


@app.on_event("startup")
async def startup_event():
    """Startup event"""
    logger.info("DevOps Copilot RAG starting up")
    logger.info(f"Debug mode: {settings.DEBUG}")


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event"""
    logger.info("DevOps Copilot RAG shutting down")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to DevOps Copilot RAG",
        "version": "1.0.0",
        "docs_url": "/docs"
    }


@app.get("/version")
async def get_version():
    """Get application version"""
    return {"version": "1.0.0"}


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host=settings.FASTAPI_HOST,
        port=settings.FASTAPI_PORT,
        log_level="info"
    )
