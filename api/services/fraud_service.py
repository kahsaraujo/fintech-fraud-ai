import pandas as pd
import logging
from api.schemas.prediction import PredictionRequest, PredictionResponse
from api.ml.model_loader import ModelLoader

logger = logging.getLogger(__name__)

class FraudService:
    @staticmethod
    def predict(request: PredictionRequest) -> PredictionResponse:
        try:
            # 1. Obter modelo e scaler
            model = ModelLoader.get_model()
            scaler = ModelLoader.get_scaler()

            # 2. Transformar dados em DataFrame
            # Mapeamos as entradas em inglês para as colunas originais (pt-BR) esperadas pelo Scaler/Modelo
            data = pd.DataFrame([{
                "valor_transacao": request.transaction_amount,
                "hora_transacao": request.transaction_hour,
                "limite_credito": request.credit_limit,
                "transacoes_anteriores": request.previous_transactions
            }])

            # 3. Normalizar
            data_scaled = scaler.transform(data)

            # 4. Previsão
            prediction = model.predict(data_scaled, verbose=0)
            probability = float(prediction[0][0])

            # 5. Classificação de risco
            if probability < 0.30:
                risk_level = "low"
            elif probability < 0.60:
                risk_level = "medium"
            elif probability < 0.85:
                risk_level = "high"
            else:
                risk_level = "critical"
                
            # Classificação de fraude detectada (>= 0.60 entra na categoria medium alta/high)
            is_fraud = probability >= 0.60

            return PredictionResponse(
                fraud_probability=probability,
                is_fraud=is_fraud,
                risk_level=risk_level
            )
        except Exception as e:
            logger.error(f"Error during prediction: {str(e)}")
            raise e
