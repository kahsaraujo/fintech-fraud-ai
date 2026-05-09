from pydantic import BaseModel, Field, ConfigDict

class PredictionRequest(BaseModel):
    transaction_amount: float = Field(..., description="The financial amount of the transaction", json_schema_extra={"examples": [1500.50]})
    transaction_hour: int = Field(..., description="The hour of the transaction (0-23)", ge=0, le=23, json_schema_extra={"examples": [14]})
    credit_limit: float = Field(..., description="The credit limit of the account", json_schema_extra={"examples": [5000.00]})
    previous_transactions: int = Field(..., description="Number of previous transactions by the user", ge=0, json_schema_extra={"examples": [25]})

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "transaction_amount": 1500.50,
                    "transaction_hour": 14,
                    "credit_limit": 5000.00,
                    "previous_transactions": 25
                }
            ]
        }
    )

class PredictionResponse(BaseModel):
    fraud_probability: float = Field(..., description="Probability of the transaction being fraudulent (0.0 to 1.0)", json_schema_extra={"examples": [0.15]})
    is_fraud: bool = Field(..., description="Boolean indicating if the transaction is considered fraudulent based on risk", json_schema_extra={"examples": [False]})
    risk_level: str = Field(..., description="Risk classification: low, medium, high, or critical", json_schema_extra={"examples": ["low"]})

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "fraud_probability": 0.15,
                    "is_fraud": False,
                    "risk_level": "low"
                }
            ]
        }
    )
