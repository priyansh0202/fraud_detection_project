from pathlib import Path
import logging
import time
import uuid

import pandas as pd

from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import Request
from fastapi.responses import JSONResponse

from fastapi.middleware.cors import CORSMiddleware

from src.api import dependencies

from src.api.dependencies import get_predictor

from src.api.models import (
    TransactionRequest,
    BatchTransactionRequest,
    PredictionResponse,
    BatchPredictionResponse,
    HealthResponse,
    ModelInfoResponse
)

from src.inference.predictor import FraudPredictor

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="Fraud Detection API",
    description="Production Fraud Detection Service",
    version="1.0.0"
)


tags_metadata = [
    {
        "name": "System",
        "description": "System health and information endpoints",
    },
    {
        "name": "Predictions",
        "description": "Fraud prediction endpoints",
    },
]

app = FastAPI(
    title="Fraud Detection API",
    description="Production Fraud Detection Service",
    version="1.0.0",
    openapi_tags=tags_metadata,
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


BASE_DIR = Path(__file__).resolve().parents[2]

ARTIFACTS_DIR = BASE_DIR / "models" / "artifacts" / "production"


@app.on_event("startup")
async def startup():

    logger.info(
        "Loading FraudPredictor..."
    )

    print("Artifacts:", ARTIFACTS_DIR)
    print("Exists:", ARTIFACTS_DIR.exists())
    
    dependencies.predictor = FraudPredictor(
        ARTIFACTS_DIR
    )

    logger.info(
        "FraudPredictor loaded successfully."
    )


@app.middleware("http")
async def log_requests(request: Request, call_next):

    request_id = str(uuid.uuid4())

    start = time.time()

    logger.info(
        f"[{request_id}] {request.method} {request.url.path}"
    )

    response = await call_next(request)

    duration = round(
        (time.time() - start) * 1000,
        2
    )

    logger.info(
        f"[{request_id}] "
        f"{response.status_code} "
        f"{duration} ms"
    )

    return response 


@app.exception_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc: Exception
):

    logger.exception(exc)

    return JSONResponse(

        status_code=500,

        content={
            "error": str(exc)
        }

    ) 


@app.get("/", tags=["System"])
async def root():

    return {
        "service": "Fraud Detection API",
        "version": "1.0.0"
    }  
   


@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["System"]
)
async def health():

    predictor = dependencies.predictor

    return {

        "status": "healthy",

        "model_loaded": predictor is not None,

        "version": (
            predictor.metadata["model_version"]
            if predictor
            else "unknown"
        )

    }


@app.get(
    "/model-info",
    response_model=ModelInfoResponse,
    tags=["System"]
)
async def model_info():

    predictor = get_predictor()

    return predictor.get_model_info()


@app.post(
    "/predict",
    response_model=PredictionResponse,
    tags=["Predictions"]
)
async def predict(
    transaction: TransactionRequest,
    explain: bool = True
):
    """
    Predict fraud for a single transaction.
    """

    predictor = get_predictor()

    try:

        df = pd.DataFrame(
            [transaction.model_dump(exclude_none=True)]
        )

        result = predictor.predict(
            df,
            explain=explain
        )

        return result

    except Exception as e:

        logger.exception(e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.post(
    "/predict-batch",
    response_model=BatchPredictionResponse,
    tags=["Predictions"]
)
async def predict_batch(
    batch: BatchTransactionRequest
):
    """
    Predict fraud for multiple transactions.
    """

    predictor = get_predictor()

    if len(batch.transactions) > 1000:

        raise HTTPException(
            status_code=400,
            detail="Maximum batch size is 1000."
        )

    try:

        df = pd.DataFrame(

            [
                txn.model_dump(exclude_none=True)
                for txn in batch.transactions
            ]

        )

        predictions = predictor.predict_batch(df)

        return {
            "predictions": predictions
        }

    except Exception as e:

        logger.exception(e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        ) 