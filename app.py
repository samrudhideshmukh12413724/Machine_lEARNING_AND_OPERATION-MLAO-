from fastapi import FastAPI
from pydantic import BaseModel
import joblib

# Create FastAPI application
app = FastAPI(title="Iris ML Model API")

# Load trained model
model = joblib.load("model.joblib")

# Input data structure
class IrisFeatures(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float


# Home endpoint
@app.get("/")
def home():
    return {"message": "Iris ML Model API is running"}


# Prediction endpoint
@app.post("/predict")
def predict(features: IrisFeatures):

    input_data = [[
        features.sepal_length,
        features.sepal_width,
        features.petal_length,
        features.petal_width
    ]]

    prediction = model.predict(input_data)

    class_names = ["setosa", "versicolor", "virginica"]

    predicted_class = class_names[int(prediction[0])]

    return {
        "prediction": predicted_class
    }