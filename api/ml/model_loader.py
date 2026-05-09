import os
import joblib
import logging
from typing import Any

import tensorflow as tf # type: ignore
from tensorflow.keras.models import load_model # type: ignore

logger = logging.getLogger(__name__)

class ModelLoader:
    _model: Any = None
    _scaler: Any = None

    @classmethod
    def load_artifacts(cls):
        """Carrega o modelo e o scaler de forma única (Singleton)."""
        if cls._model is not None and cls._scaler is not None:
            return

        try:
            # BASE_DIR aponta para o diretorio "api"
            BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            model_path = os.path.join(BASE_DIR, "fraud_model.keras")
            scaler_path = os.path.join(BASE_DIR, "scaler.pkl")

            logger.info("Loading ML artifacts...")
            
            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Model file not found at {model_path}")
            if not os.path.exists(scaler_path):
                raise FileNotFoundError(f"Scaler file not found at {scaler_path}")

            cls._model = load_model(model_path)
            cls._scaler = joblib.load(scaler_path)
            
            logger.info("ML artifacts loaded successfully.")
        except Exception as e:
            logger.error(f"Error loading ML artifacts: {e}")
            raise RuntimeError(f"Failed to load ML artifacts: {e}")

    @classmethod
    def get_model(cls) -> Any:
        if cls._model is None:
            cls.load_artifacts()
        if cls._model is None:
            raise RuntimeError("Model is not loaded.")
        return cls._model

    @classmethod
    def get_scaler(cls) -> Any:
        if cls._scaler is None:
            cls.load_artifacts()
        if cls._scaler is None:
            raise RuntimeError("Scaler is not loaded.")
        return cls._scaler
