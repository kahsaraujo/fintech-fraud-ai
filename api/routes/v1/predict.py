from fastapi import APIRouter, HTTPException, status
from api.schemas.prediction import PredictionRequest, PredictionResponse
from api.services.fraud_service import FraudService
import logging

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Fraud Detection"])

@router.post(
    "/predict", 
    response_model=PredictionResponse,
    summary="Predict fraud probability",
    description="Analyzes transaction data to determine the probability of fraud, risk level, and whether the transaction is considered fraudulent."
)
def predict_fraud(request: PredictionRequest):
    """
    Analyzes a transaction to predict the likelihood of fraud.
    Used by DeepAudit Tool / FluxMind AI for intelligent financial decision-making.
    """
    try:
        response = FraudService.predict(request)
        return response
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while processing the fraud prediction."
        )
