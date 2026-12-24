
from contextlib import asynccontextmanager

import joblib
from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.core.config import MODEL_PATH
from app.routes.prediction import router as prediction_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load model during application startup
    app.state.model = joblib.load(MODEL_PATH)

    print("ML model loaded successfully!")

    yield

    # Cleanup during shutdown
    app.state.model = None


app = FastAPI(
    title="Mental Health Score Predictor API",
    description="API for predicting mental health scores using machine learning.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://mental-health-frontend-tof2.onrender.com"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# Register prediction routes
app.include_router(prediction_router)


@app.get("/")
def root():
    return {
        "message": "Mental Health Score Predictor API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }
