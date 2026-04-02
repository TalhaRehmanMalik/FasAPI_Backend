from fastapi import APIRouter
from src.core.logging import logger

router = APIRouter(tags=["Health"])

@router.get("/")
async def root():
    logger.info("Root endpoint accessed")
    return {"message": "AI Assistant API", "status": "running"}

@router.get("/health")
async def health_check():
    return {"status": "healthy"}
