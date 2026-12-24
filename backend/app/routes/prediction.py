
import logging

from fastapi import APIRouter, HTTPException, Request

from app.schemas.prediction import (
    PredictionRequest,
    PredictionResponse,
)
from app.services.predictor import predict_mental_health

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1",
    tags=["Predictions"],
)


@router.post(
    "/predict",
    response_model=PredictionResponse,
)
def predict(
    data: PredictionRequest,
    request: Request,
):
    try:
        model = request.app.state.model

        input_data = data.model_dump()

        predicted_score = predict_mental_health(
            model=model,
            input_data=input_data,
        )

        return PredictionResponse(
            predicted_score=predicted_score
        )

    except Exception as e:
        logger.exception("Prediction failed")

        raise HTTPException(
            status_code=500,
            detail="An error occurred while generating the prediction.",
        ) from e
