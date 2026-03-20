# 🚀 End-to-End MLOps Pipeline using Databricks, MLflow & FastAPI

## 📌 Overview

This project demonstrates a complete MLOps workflow including:

* Data Engineering using PySpark
* Model Training with MLflow
* Model Registry
* Batch Inference
* Model Serving using FastAPI

---

## 🧱 Architecture

Raw Data → PySpark ETL → Delta Table → ML Model → MLflow Tracking
→ Model Registry → Batch Inference → FastAPI API → Predictions

---

## ⚙️ Tech Stack

* Databricks Community Edition
* PySpark
* Delta Lake
* MLflow
* Scikit-learn
* FastAPI
* Uvicorn

---

## 📊 Part 1 — Data Engineering

* Generated synthetic dataset (~100K rows)
* Performed:

  * Null handling
  * Duplicate removal
  * Feature engineering
* Saved as Delta Table

---

## 🤖 Part 2 — Model Training

* Model: Logistic Regression
* Tracked using MLflow:

  * Accuracy
  * Model artifacts
  * Tags
* Registered model in MLflow Model Registry

---

## 📦 Part 3 — Batch Inference

* Loaded model from MLflow
* Performed predictions on dataset
* Stored predictions as Delta Table

---

## 🌐 Part 4 — FastAPI Serving

### Run API

```bash
uvicorn app:app --reload
```

### Swagger UI

http://127.0.0.1:8000/docs

---

### Sample Request

```json
{
  "age": 30,
  "salary": 40000,
  "experience": 5,
  "salary_per_exp": 7000
}
```

---

### Sample Response

```json
{
  "prediction": [0]
}
```

---

## 📈 Monitoring

* `/metrics` endpoint added
* Basic health check implemented

---

## ⚠️ Note

Due to limitations of Databricks Community Edition:

* MLflow model was exported locally for FastAPI serving
* In production, MLflow Model Serving or cloud deployment would be used

---

## 🚀 Future Improvements

* CI/CD using GitHub Actions
* Docker containerization
* Real-time monitoring & drift detection

---

## 👨‍💻 Author

Roshan Kature 