from pydantic_settings import BaseSettings
from src.core.logging import logger

class Settings(BaseSettings):
    
    DB_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_USER: str
    SMTP_PASS: str
    SMTP_FROM: str
    GROQ_API_KEY: str       
    BASE_URL: str
    
    class Config:
        env_file = ".env"

settings = Settings()
logger.info("Configuration loaded")
