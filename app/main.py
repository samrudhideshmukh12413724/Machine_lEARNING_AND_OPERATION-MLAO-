
from fastapi import FastAPI
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import joblib
import numpy as np
import time
from fastapi import Request

# Initialize FastAPI
app = FastAPI(
    title="Iris ML Prediction API",
    description="ML model with Prometheus monitoring",
    version="1.0"
)

# Load trained model
artifact = joblib.load("artifacts/iris_model.pkl")
model = artifact["model"]
target_names = artifact["target_names"]

# ----------------------------------
# PROMETHEUS METRICS
# ----------------------------------

# 1. Total prediction requests
REQUEST_COUNT = Counter(
    "ml_prediction_requests_total",
    "Total number of prediction requests"
)

# 2. Total prediction errors
ERROR_COUNT = Counter(
    "ml_prediction_errors_total",
    "Total number of failed prediction requests"
)

# 3. Prediction request latency
PREDICTION_LATENCY = Histogram(
    "ml_prediction_latency_seconds",
    "Time taken to process prediction requests"
)

# 4. Total successful predictions
PREDICTION_COUNT = Counter(
    "ml_predictions_total",
    "Total number of successful predictions"
)


# Middleware to monitor every prediction request
@app.middleware("http")
async def monitor_prediction_requests(request: Request, call_next):

    # Monitor only the prediction endpoint
    if request.url.path == "/predict" and request.method == "POST":

        # Increment total requests
        REQUEST_COUNT.inc()

        # Start latency measurement
        start_time = time.perf_counter()

        try:
            response = await call_next(request)

            # Count unsuccessful HTTP responses
            if response.status_code >= 400:
                ERROR_COUNT.inc()

            return response

        except Exception:
            # Count unexpected application errors
            ERROR_COUNT.inc()
            raise

        finally:
            # Record request processing time
            elapsed_time = time.perf_counter() - start_time
            PREDICTION_LATENCY.observe(elapsed_time)

    return await call_next(request)


# ----------------------------------
# INPUT DATA VALIDATION
# ----------------------------------

class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)

# ----------------------------------
# HEALTH ENDPOINT
# ----------------------------------

@app.get("/health")
def health():
    return {"status": "healthy"}

# ----------------------------------
# PREDICTION ENDPOINT
# ----------------------------------

@app.post("/predict")
def predict(data: IrisInput):

    # Count every request reaching this endpoint
    REQUEST_COUNT.inc()

    # Start measuring time
    start_time = time.perf_counter()

    try:
        # Prepare input features
        input_data = np.array([[
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]])

        # Generate prediction
        prediction = model.predict(input_data)[0]

        # Convert prediction to flower name
        flower_name = target_names[prediction]

        # Increment successful prediction counter
        PREDICTION_COUNT.inc()

        return {
            "prediction": flower_name
        }

    except Exception:
        # Count failed prediction
        ERROR_COUNT.inc()
        raise

    finally:
        # Record prediction request latency
        elapsed_time = time.perf_counter() - start_time
        PREDICTION_LATENCY.observe(elapsed_time)

# ----------------------------------
# PROMETHEUS METRICS ENDPOINT
# ----------------------------------

@app.get("/metrics")
def metrics():

    metrics_data = generate_latest()

    return Response(
        content=metrics_data,
        media_type=CONTENT_TYPE_LATEST
    )
