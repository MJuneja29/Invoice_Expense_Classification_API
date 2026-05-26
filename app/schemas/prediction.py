from pydantic import BaseModel, Field, field_validator
from typing import List, Optional

class PredictionRequest(BaseModel):
    text: str = Field(..., json_schema_extra={"example": "AWS monthly cloud hosting bill"}, description="The invoice or expense text to classify")

    @field_validator('text')
    def text_must_not_be_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('Text field cannot be empty or whitespace only.')
        return v

class BatchPredictionRequest(BaseModel):
    texts: List[str] = Field(..., json_schema_extra={"example": ["AWS cloud hosting charges", "FedEx shipment payment"]})
    
    @field_validator('texts')
    def texts_must_not_be_empty(cls, v):
        if not v:
            raise ValueError('Batch texts array cannot be empty.')
        return v

class PredictionResponse(BaseModel):
    category: str = Field(..., json_schema_extra={"example": "Cloud/Software"})
    confidence: float = Field(..., json_schema_extra={"example": 0.96})

class BatchPredictionItem(BaseModel):
    text: str
    category: Optional[str] = None
    confidence: Optional[float] = None
    error: Optional[str] = None

class BatchPredictionResponse(BaseModel):
    predictions: List[BatchPredictionItem]
