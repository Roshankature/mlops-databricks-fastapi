from fastapi import FastAPI
import mlflow.pyfunc
import pandas as pd

app = FastAPI()

# Load model (local MLflow model)
model = mlflow.pyfunc.load_model("./mlops_model")


# Drift detection function
def check_drift(data):
    try:
        if data["salary"] > 100000:
            return "drift_detected"
        return "no_drift"
    except:
        return "unknown"


# Home endpoint
@app.get("/")
def home():
    return {"message": "MLOps API is running 🚀"}


# Prediction endpoint
@app.post("/predict")
def predict(data: dict):
    try:
        # Convert input to DataFrame
        df = pd.DataFrame([data])

        # Ensure correct datatypes
        df = df.astype({
            "age": "int32",
            "salary": "float64",
            "experience": "float64",
            "salary_per_exp": "float64"
        })

        # Prediction
        prediction = model.predict(df)

        # Drift check
        drift_status = check_drift(data)

        return {
            "input": data,
            "prediction": prediction.tolist(),
            "drift": drift_status
        }

    except Exception as e:
        return {"error": str(e)}


# Monitoring endpoint
@app.get("/metrics")
def metrics():
    return {
        "model_name": "mlops_model",
        "version": 1,
        "status": "healthy"
    }