from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

class PredictionRequest(BaseModel):
    features: list

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(request: PredictionRequest):
    # Dummy prediction
    prediction = random.choice([0, 1])
    confidence = random.uniform(0.7, 0.99)
    return {
        "prediction": prediction,
        "confidence": round(confidence, 2),
        "features_received": len(request.features)
    }

@app.get("/")
def root():
    return {"message": "ML Model API", "version": "1.0.0"}
