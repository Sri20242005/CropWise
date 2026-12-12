
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import joblib
import numpy as np
from pathlib import Path

# Initialize FastAPI
app = FastAPI(title="CropWise API")

# Allow React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://crop-wise-gamma.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained Random Forest model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "crop_recommendation_model.pkl"

model = joblib.load(MODEL_PATH)


# Input data structure
class CropInput(BaseModel):
    N: float = Field(ge=0)
    P: float = Field(ge=0)
    K: float = Field(ge=0)
    temperature: float
    humidity: float = Field(ge=0, le=100)
    ph: float = Field(ge=0, le=14)
    rainfall: float = Field(ge=0)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to CropWise API",
        "status": "API is running"
    }


# Crop prediction endpoint
@app.post("/predict")
def predict_crop(data: CropInput):

    input_data = np.array([[
        data.N,
        data.P,
        data.K,
        data.temperature,
        data.humidity,
        data.ph,
        data.rainfall
    ]])

    prediction = model.predict(input_data)

    return {
        "recommended_crop": str(prediction[0]),
        "message": "Crop prediction successful"
    }
