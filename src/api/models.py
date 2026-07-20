from typing import List, Optional, Union
from pydantic import BaseModel, Field, ConfigDict


# =====================================================
# Request Models
# =====================================================

class TransactionRequest(BaseModel):
    """
    Input schema for a single transaction.

    Only the most common raw columns are explicitly defined.
    All engineered features are accepted through extra="allow".
    """

    TransactionID: Optional[int] = Field(
        default=None,
        description="Unique transaction ID"
    )

    TransactionAmt: float = Field(
        ...,
        gt=0,
        description="Transaction amount"
    )

    ProductCD: Optional[str] = None

    card1: Optional[int] = None
    card2: Optional[float] = None
    card3: Optional[float] = None
    card4: Optional[str] = None
    card5: Optional[float] = None
    card6: Optional[str] = None

    addr1: Optional[float] = None
    addr2: Optional[float] = None

    dist1: Optional[float] = None
    dist2: Optional[float] = None

    P_emaildomain: Optional[str] = None
    R_emaildomain: Optional[str] = None

    DeviceType: Optional[str] = None
    DeviceInfo: Optional[str] = None

    model_config = ConfigDict(
        extra="allow"
    )


class BatchTransactionRequest(BaseModel):
    """
    Batch prediction request.
    """

    transactions: List[TransactionRequest]


# =====================================================
# Prediction Models
# =====================================================

class FeatureExplanation(BaseModel):
    """
    SHAP explanation for one feature.
    """

    feature: str

    value: Optional[
        Union[int, float, str, bool]
    ] = None

    shap_value: float

    abs_shap: float


class PredictionResponse(BaseModel):
    """
    Output of FraudPredictor.predict()
    """

    TransactionID: Optional[int] = None

    fraud_probability: float

    is_fraud_prediction: bool

    threshold_used: float

    confidence_level: str

    model_version: str

    prediction_time_ms: float

    top_features: Optional[
        List[FeatureExplanation]
    ] = None

    business_narrative: Optional[str] = None


class BatchPredictionResponse(BaseModel):
    """
    Batch prediction response.
    """

    predictions: List[PredictionResponse]


# =====================================================
# Health Endpoint
# =====================================================

class HealthResponse(BaseModel):
    status: str

    model_loaded: bool

    version: str


# =====================================================
# Model Info Endpoint
# =====================================================
class TestMetrics(BaseModel):
    roc_auc: float
    pr_auc: float
    f1_score: float

class ModelInfoResponse(BaseModel):

    model_name: str

    model_version: str

    model_type: str

    threshold: float

    features: int

    test_metrics: TestMetrics