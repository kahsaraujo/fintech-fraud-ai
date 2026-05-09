import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.ml.model_loader import ModelLoader
from api.routes.v1 import health, predict

# Configurar logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events.
    Ensures that ML models are loaded exactly once when the API starts.
    """
    logger.info("Starting up DeepAudit API...")
    try:
        ModelLoader.load_artifacts()
    except Exception as e:
        logger.error(f"Failed to load ML artifacts during startup: {e}")
    yield
    logger.info("Shutting down DeepAudit API...")

app = FastAPI(
    title="DeepAudit AI API",
    description="Professional Antifraud AI Engine. Developed for integration with FluxMind AI Agents.",
    version="1.0.0",
    lifespan=lifespan,
    contact={
        "name": "Karina Santos",
    }
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Roteadores (/api/v1)
app.include_router(health.router, prefix="/api/v1")
app.include_router(predict.router, prefix="/api/v1")

@app.get("/", include_in_schema=False)
def root():
    return {"message": "Welcome to DeepAudit AI API. Visit /docs for Swagger documentation."}