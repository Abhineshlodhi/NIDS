import joblib
import pandas as pd
import numpy as np
import os
from django.conf import settings

class NIDSPredictor:
    def __init__(self, model_name='DecisionTree'):
        self.model_name = model_name
        self.models_dir = os.path.join(settings.BASE_DIR, 'models')
        self.model = None
        self.scaler = None
        self.feature_names = None
        self.load_model()

    def load_model(self):
        try:
            model_path = os.path.join(self.models_dir, f"{self.model_name}_model.pkl")
            scaler_path = os.path.join(self.models_dir, f"{self.model_name}_scaler.pkl")
            features_path = os.path.join(self.models_dir, f"{self.model_name}_feature_names.pkl")

            if not all(os.path.exists(p) for p in [model_path, scaler_path, features_path]):
                raise FileNotFoundError(f"Model files for {self.model_name} not found in {self.models_dir}")

            self.model = joblib.load(model_path)
            self.scaler = joblib.load(scaler_path)
            self.feature_names = joblib.load(features_path)
            print(f"Successfully loaded {self.model_name} model.")
        except Exception as e:
            print(f"Error loading model {self.model_name}: {e}")
            raise

    def preprocess(self, df):
        # 1. Strip column names
        df.columns = df.columns.str.strip()
        
        # 2. Ensure all required features exist, fill missing with 0
        # (This handles cases where uploaded CSV might miss some columns)
        for col in self.feature_names:
            if col not in df.columns:
                df[col] = 0
        
        # 3. Select only required features in correct order
        X = df[self.feature_names]
        
        # 4. Handle missing values (if any remain)
        X = X.fillna(0)
        
        # 5. Scale features
        X_scaled = self.scaler.transform(X)
        return X_scaled

    def predict(self, df):
        """
        Args:
            df (pd.DataFrame): Input dataframe containing traffic features.
        Returns:
            results (list): List of dictionaries containing prediction and confidence.
        """
        if self.model is None:
            self.load_model()

        X_scaled = self.preprocess(df)
        
        predictions = self.model.predict(X_scaled)
        
        # Get probabilities if supported
        if hasattr(self.model, "predict_proba"):
            probs = self.model.predict_proba(X_scaled)
            confidence = np.max(probs, axis=1)
        else:
            confidence = np.ones(len(predictions)) # Default to 1.0 if no proba

        # Map binary 0/1 to labels if needed, or keep as is.
        # Based on user code: 0=BENIGN, 1=ATTACK
        labels = ['BENIGN' if p == 0 else 'ATTACK' for p in predictions]

        return list(zip(labels, confidence))
