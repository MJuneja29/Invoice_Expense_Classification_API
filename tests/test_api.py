import pytest
from fastapi.testclient import TestClient
from app.main import app
import os
import joblib

# Wait to instantiate the test client and mock dependencies if needed
client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_predict_valid_request():
    payload = {"text": "AWS monthly cloud hosting bill"}
    response = client.post("/predict", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert "category" in data
    assert "confidence" in data
    assert isinstance(data["confidence"], float)

def test_predict_empty_request():
    payload = {"text": ""}
    response = client.post("/predict", json=payload)
    
    # Pydantic validation error should return 422 Unprocessable Entity
    assert response.status_code == 422
    data = response.json()
    assert "detail" in data

def test_predict_batch_request():
    payload = {
        "texts": [
            "AWS cloud hosting charges",
            "FedEx shipment payment"
        ]
    }
    response = client.post("/predict/batch", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert "predictions" in data
    assert len(data["predictions"]) == 2
    assert "category" in data["predictions"][0]
