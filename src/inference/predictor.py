from pathlib import Path
import json
import joblib
import shap
import time 
import pandas as pd
import numpy as np


class FraudPredictor:

    def __init__(self, artifacts_dir):

        self.artifacts_dir = Path(artifacts_dir)

        if not self.artifacts_dir.exists():
            raise FileNotFoundError(
                f"Artifacts directory not found: {self.artifacts_dir}"
            )

        self.required_files = {
            "model": "model.pkl",
            "frequency_maps": "frequency_maps.pkl",
            "feature_cols": "feature_cols.json",
            "metadata": "model_metadata.json"
        }

        self._load_artifacts()

        self.confidence_thresholds = {
            "VERY_HIGH": 0.95,
            "HIGH": 0.85,
            "MEDIUM": 0.70,
            "LOW": 0.50
        }

        print("=" * 60)
        print("FraudPredictor Loaded Successfully")
        print(f"Model Name    : {self.metadata['model_name']}")
        print(f"Version       : {self.metadata['model_version']}")
        print(f"Features      : {len(self.feature_cols)}")
        print("=" * 60)

    def _load_artifacts(self):
        """
        Load every production artifact.
        """

        for filename in self.required_files.values():

            file_path = self.artifacts_dir / filename

            if not file_path.exists():
                raise FileNotFoundError(
                    f"Missing artifact: {filename}"
                )

        self.model = joblib.load(
            self.artifacts_dir / "model.pkl"
        )

        self.frequency_maps = joblib.load(
            self.artifacts_dir / "frequency_maps.pkl"
        )

        with open(
            self.artifacts_dir / "feature_cols.json",
            "r"
        ) as f:

            self.feature_cols = json.load(f)

        with open(
            self.artifacts_dir / "model_metadata.json",
            "r"
        ) as f:

            self.metadata = json.load(f)

        self.explainer = shap.TreeExplainer(
            self.model
        )

    def _validate_input(self, X):

        if X is None:
            return False, "Input cannot be None."

        if not isinstance(X, pd.DataFrame):
            return False, (
                f"Expected pandas DataFrame, got {type(X).__name__}"
            )

        if X.empty:
            return False, "Input DataFrame is empty."

        return True, "OK"
    
    def _get_confidence_level(self, probability):

        if probability >= self.confidence_thresholds["VERY_HIGH"]:
            return "VERY HIGH"
        elif probability >= self.confidence_thresholds["HIGH"]:
            return "HIGH"
        elif probability >= self.confidence_thresholds["MEDIUM"]:
            return "MEDIUM"
        elif probability >= self.confidence_thresholds["LOW"]:
            return "LOW"
        return "VERY LOW"

    def _encode_categoricals(self, df):
        """
        Apply saved frequency encoding maps.
        Unknown categories receive 0.
        """

        df = df.copy()

        column_map = {
            "ProductCD": "productcd",
            "P_emaildomain": "P_emaildomain",
            "R_emaildomain": "R_emaildomain",
            "DeviceInfo": "DeviceInfo"
        }

        for original_col, map_key in column_map.items():

            if (
                original_col in df.columns
                and map_key in self.frequency_maps
            ):

                df[f"{original_col}_freq"] = (
                    df[original_col]
                    .map(self.frequency_maps[map_key])
                    .fillna(0)
                )

        return df

    def _preprocess(self, df):
        """
        Apply the same feature engineering used during training.
        """

        df = df.copy()

    # --------------------------------------------------
    # Missingness Flags
    # --------------------------------------------------

        missing_flags = {
        "has_P_emaildomain": "P_emaildomain",
        "has_R_emaildomain": "R_emaildomain",
        "has_card2": "card2",
        "has_card3": "card3",
        "has_addr1": "addr1",
        "has_dist1": "dist1"
        }

        for new_col, original_col in missing_flags.items():

            if original_col in df.columns:
                df[new_col] = df[original_col].notna().astype(int)
            else:
                df[new_col] = 0

    # --------------------------------------------------
    # Log Amount
    # --------------------------------------------------

        if "TransactionAmt" in df.columns:

            df["log_amount"] = np.log1p(
                df["TransactionAmt"]
            )

    # --------------------------------------------------
    # Mobile Flag
    # --------------------------------------------------

        if "DeviceType" in df.columns:

            df["is_mobile"] = (

            df["DeviceType"]

            .fillna("")

            .str.lower()

            .eq("mobile")

            .astype(int)

        )

        else:

            df["is_mobile"] = 0

    # --------------------------------------------------
    # Amount Bucket
    # --------------------------------------------------

        if "TransactionAmt" in df.columns:

            df["amount_bucket"] = pd.cut(

            df["TransactionAmt"],

            bins=[0, 10, 50, 200, 1000, np.inf],

            labels=[0, 1, 2, 3, 4]

            ).astype(float)

    # --------------------------------------------------
    # Frequency Encoding
    # --------------------------------------------------

        df = self._encode_categoricals(df)

    # --------------------------------------------------
    # UID Feature
    # --------------------------------------------------

        uid_cols = [
        "card1",
        "card2",
        "addr1"
        ]

        if all(col in df.columns for col in uid_cols):

            df["uid"] = (

                df["card1"].fillna(-1).astype(str)

                + "_"

                + df["card2"].fillna(-1).astype(str)

                + "_"

                + df["addr1"].fillna(-1).astype(str)

            )

    # --------------------------------------------------
    # Historical Features
    # --------------------------------------------------

        historical_features = [

            "uid_transaction_count",
            "uid_total_amount",
            "uid_avg_amount",
            "uid_stddev_amount",
            "uid_min_amount",
            "uid_max_amount",

            "amount_zscore_per_uid",
            "amount_ratio_to_uid_avg",

            "uid_count_1h",
            "uid_count_1d",
            "uid_count_7d"

        ]

        for feature in historical_features:

            if feature not in df.columns:

                df[feature] = np.nan

    # --------------------------------------------------
    # Final Feature Selection
    # --------------------------------------------------

        df = self._select_features(df)

        numeric_columns = [
            "TransactionAmt",
            "card1",
            "card2",
            "card3",
            "card5",
            "addr1",
            "addr2",
            "dist1",
            "dist2",
            ]
        
        for col in numeric_columns:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        for col in df.columns:
            if df[col].dtype == "object":
                try:
                    df[col] = pd.to_numeric(df[col])
                except Exception:
                    pass
                
        return df

    def _select_features(self, df):
        """
        Return features in the exact order used during training.
        Missing columns are added as NaN.
        """

        df = df.copy()

        missing_cols = [
            c
            for c in self.feature_cols
            if c not in df.columns
        ]

        if missing_cols:

            missing_df = pd.DataFrame(
                np.nan,
                index=df.index,
                columns=missing_cols
            )

            df = pd.concat(
                [df, missing_df],
                axis=1
            )

        return df[self.feature_cols]
    
    def _explain_prediction(self, X_row, top_n=5):
        """
        Generate SHAP explanation for one prediction.
        """

        shap_values = self.explainer.shap_values(X_row)

        if isinstance(shap_values, list):
            shap_values = shap_values[0]

        shap_row = shap_values[0]

        explanation = pd.DataFrame({

            "feature": X_row.columns,

            "value": X_row.iloc[0].values,

            "shap_value": shap_row

        })

        explanation["abs_shap"] = (
            explanation["shap_value"].abs()
        )

        explanation = (
            explanation
            .sort_values(
                "abs_shap",
                ascending=False
            )
            .head(top_n)
        )

        results = []

        for _, row in explanation.iterrows():

            results.append({

                "feature": row["feature"],

                "value": (
                    None
                    if pd.isna(row["value"])
                    else row["value"]
                ),

                "shap_value": round(
                    float(row["shap_value"]),
                    4
                ),

                "abs_shap": round(
                    float(row["abs_shap"]),
                    4
                )
            })

        return results

    def _generate_narrative(self, top_features, probability
    ):
        """
        Generate business-friendly explanation.
        """

        lines = []

        lines.append(
            f"Fraud probability: {probability:.2%}"
        )

        lines.append("")
        lines.append(
            "Key contributing factors:"
        )

        for i, feat in enumerate(
            top_features,
            start=1
        ):

            arrow = (
                "↑"
                if feat["shap_value"] > 0
                else "↓"
            )

            lines.append(

                f"{i}. {arrow} "

                f"{feat['feature']} "

                f"(value={feat['value']}) "

                f"SHAP={feat['shap_value']:.4f}"

            )

        return "\n".join(lines)

    def predict(self, X, explain=True
    ):
        """
        Predict fraud for a single transaction.

        Parameters
        ----------
        X : pandas.DataFrame
            Single-row DataFrame
        explain : bool
            Whether to include SHAP explanations

        Returns
        -------
        dict
        """

        start_time = time.time()

        valid, message = self._validate_input(X)

        if not valid:
            raise ValueError(message)

        if len(X) != 1:
            raise ValueError(
                "predict() expects exactly one transaction."
            )

        original_df = X.copy()

        X = self._preprocess(X)

        probability = float(
            self.model.predict_proba(X)[0][1]
        )

        threshold = self.metadata["threshold"]

        prediction = probability >= threshold

        response = {

            "TransactionID": (
                int(original_df["TransactionID"].iloc[0])
                if "TransactionID" in original_df.columns
                else None
            ),

            "fraud_probability": round(
                probability,
                6
            ),

            "is_fraud_prediction": prediction,

            "threshold_used": threshold,

            "confidence_level": self._get_confidence_level(
                probability
            ),

            "model_version": self.metadata[
                "model_version"
            ]
        }

        response["prediction_time_ms"] = round(
            (time.time() - start_time) * 1000,
            2
        )

        if explain:

            top_features = self._explain_prediction(X)

            response["top_features"] = top_features

            response["business_narrative"] = (
                self._generate_narrative(
                    top_features,
                    probability
                )
            )

        return response
    
    def predict_batch(self, X):
        """
        Batch prediction.
        """

        valid, message = self._validate_input(X)

        X = self._preprocess(X)
        
        if not valid:
            raise ValueError(message)

        results = []

        for i in range(len(X)):

            txn = X.iloc[[i]]

            results.append(
                self.predict(
                    txn,
                    explain=False
                )
            )

        return results

    def get_model_info(self):
        """
        Return model metadata.
        """

        return {

            "model_name":
                self.metadata["model_name"],

            "model_version":
                self.metadata["model_version"],

            "model_type":
                self.metadata["model_type"],

            "threshold":
                self.metadata["threshold"],

            "features":
                self.metadata["n_features"],

            "test_metrics":
                self.metadata["test_metrics"]  
        }

    def __repr__(self):

        return (

            f"FraudPredictor("

            f"model={self.metadata['model_name']}, "

            f"version={self.metadata['model_version']})"

        )
    
  