"""
Dependency module for sharing the FraudPredictor instance.

The predictor is created once during FastAPI startup and
reused for every request.
"""
from pathlib import Path
from typing import Optional

from src.inference.predictor import FraudPredictor

def load_predictor(artifacts_dir: str | Path) -> FraudPredictor:
    """
    Load the fraud prediction model once during application startup.
    """
    global predictor

    artifacts_dir = Path(artifacts_dir)

    if predictor is None:
        predictor = FraudPredictor(artifacts_dir)

    return predictor



def get_predictor() -> FraudPredictor:
    """
    Return the shared FraudPredictor instance.

    Raises:
        RuntimeError: if the predictor has not been initialized.
    """
    if predictor is None:
        raise RuntimeError(
            "FraudPredictor has not been initialized."
        )

    return predictor