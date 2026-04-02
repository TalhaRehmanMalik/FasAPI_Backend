import uvicorn
from src.core.logging import logger

if __name__ == "__main__":
    logger.info("Starting AI Assistant Backend...")
    uvicorn.run(
        "src.app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_config=None
    )
