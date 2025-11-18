"""Main FastAPI application."""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from .api.routes import router
from .config import settings
from . import __version__

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events."""
    # Startup
    logger.info("Starting Agent Tasks API...")
    try:
        settings.validate()
        logger.info("Configuration validated successfully")
    except Exception as e:
        logger.error(f"Configuration validation failed: {str(e)}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down Agent Tasks API...")


# Create FastAPI application
app = FastAPI(
    title="Agent Tasks API",
    description="Backend API for AI Agent using Microsoft Agent Framework",
    version=__version__,
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],#settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router)


@app.get("/")
async def root():
    """API information endpoint."""
    return {
        "message": "Welcome to the Agent Tasks API!",
        "name": "Agent Tasks API",
        "version": __version__,
        "model": "{messages, actions, context}",
        "description": "AI-powered task management agent",
        "status": "running",
        "endpoints": {
            "health": "/api/health",
            "chat": "/api/chat",
            "agent_chat": "/api/agent/chat",
            "agent_actions": "/api/agent/actions",
            "docs": "/docs"
        }
    }


def main():
    """Run the development server using Uvicorn."""
    uvicorn.run(
        "agent_tasks.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True,
        log_level=settings.LOG_LEVEL.lower()
    )

if __name__ == "__main__":
    main()
