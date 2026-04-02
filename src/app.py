# src/app.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.core.logging import logger
from src.db.database import init_db
from src.api.routes.auth import router as auth_router
from src.api.routes.health import router as health_router
from src.api.routes.ai_query import router as ai_router

app = FastAPI(title="AI Assistant Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    logger.info("Initializing database...")
    init_db()
    logger.info("Application startup complete")

# Include routers
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(ai_router)