# Fraud Detection System

End-to-end fraud detection system built on the IEEE-CIS Fraud Detection dataset using XGBoost, FastAPI, Docker, and Google Cloud Run.

---

## Live Demo

### Live API

https://fraud-api-1052711872085.asia-south1.run.app

### Live Dashboard

https://fraud-dashboard-1052711872085.asia-south1.run.app

### Swagger Documentation

https://fraud-api-1052711872085.asia-south1.run.app/docs

### Health Check

https://fraud-api-1052711872085.asia-south1.run.app/health

---

## Deployment

- Containerized using Docker
- Hosted on Google Cloud Run
- Google Artifact Registry for image storage
- HTTPS enabled
- Auto scaling (0–10 instances)
- Interactive Swagger documentation
- SHAP explanations for predictions

---

## Tech Stack

- Python
- FastAPI
- XGBoost
- SHAP
- Docker
- Google Cloud Run
- Google Artifact Registry
- MLflow
- Streamlit

---

## Try It

```bash
$body = @{
    TransactionID = 999
    TransactionAmt = 125.50
    ProductCD = "W"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "https://fraud-api-1052711872085.asia-south1.run.app/predict" `
    -Method POST `
    -ContentType "application/json" ` 
    -Body $body