from fastapi import APIRouter, HTTPException
from app.schemas.prediction import (
    PredictionRequest, 
    PredictionResponse, 
    BatchPredictionRequest, 
    BatchPredictionResponse
)
from app.model.predictor import predictor

router = APIRouter()

@router.post(
    "/predict", 
    response_model=PredictionResponse, 
    summary="Predict invoice category", 
    description="Predicts the expense category for a single invoice description.",
    tags=["Prediction"]
)
async def predict(request: PredictionRequest):
    try:
        category, confidence = predictor.predict(request.text)
        return PredictionResponse(category=category, confidence=confidence)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post(
    "/predict/batch", 
    response_model=BatchPredictionResponse, 
    summary="Predict categories for multiple invoices", 
    description="Predicts expense categories for a batch of invoices.",
    tags=["Prediction"]
)
async def predict_batch(request: BatchPredictionRequest):
    try:
        results = predictor.predict_batch(request.texts)
        return BatchPredictionResponse(predictions=results)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health", summary="Health Check API", tags=["System Health"])
async def health_check():
    """
    Verify if the API is running successfully.
    """
    return {"status": "ok"}
