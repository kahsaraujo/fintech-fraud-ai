# DeepAudit AI API

O **DeepAudit AI** é um poderoso e escalável **Microserviço de Motor Antifraude (Antifraud AI Engine)**. Nascido inicialmente como um modelo estático de aprendizado de máquina, o projeto evoluiu sob uma nova arquitetura profissional para atuar como uma verdadeira API acoplável (plug-and-play).

## 🎯 O Que é o Projeto?
O DeepAudit atua como o cérebro financeiro de segurança nos bastidores. Ele foi redesenhado especificamente para:
1. **Atuar como Microserviço Independente:** Pode ser consumido por qualquer front-end, back-end ou sistema de terceiros que precise avaliar transações financeiras em tempo real.
2. **Integração Nativa com Agentes de IA:** O design dos *endpoints* e a adoção rígida de *schemas* (via Pydantic) transformaram o DeepAudit em uma **Tool** de alto nível. Isso significa que ele foi preparado estruturalmente para ser chamado por Large Language Models (LLMs) e ecossistemas de agentes autônomos.
3. **Integração Destacada - FluxMind AI:** O DeepAudit é a engine oficial de prevenção à fraude do ecosistema **FluxMind AI**. Quando o agente financeiro do FluxMind identifica uma transação em andamento, ele faz uma requisição via API para o DeepAudit, que retorna não apenas a probabilidade matemática da fraude, mas uma classificação semântica pronta para o LLM interpretar (`is_fraud` e `risk_level` como `low`, `medium`, `high`, `critical`).

---

## 🧠 Arquitetura
DeepAudit follows a clean, modular architecture, splitting responsibilities to enhance maintainability and scalability:

```text
api/
├── ml/
│   └── model_loader.py       # Singleton ML Model & Scaler initialization
├── routes/
│   └── v1/                   # Versioned API endpoints
│       ├── health.py         # /api/v1/health
│       └── predict.py        # /api/v1/predict
├── schemas/
│   └── prediction.py         # Pydantic Request & Response models
├── services/
│   └── fraud_service.py      # Core business logic & ML inference
└── main.py                   # FastAPI Application Entrypoint
```

## 🚀 Tech Stack
* **Framework:** FastAPI
* **Machine Learning:** TensorFlow / Keras, Scikit-learn
* **Data Manipulation:** Pandas
* **Data Validation:** Pydantic
* **Server:** Uvicorn

## 🛠️ Endpoints

### `GET /api/v1/health`
Healthcheck endpoint to verify if the service is online.

**Response:**
```json
{
  "status": "ok"
}
```

### `POST /api/v1/predict`
Analyzes a given transaction to predict fraud probability and assess risk.

**Request (`PredictionRequest`):**
```json
{
  "transaction_amount": 1500.50,
  "transaction_hour": 14,
  "credit_limit": 5000.00,
  "previous_transactions": 25
}
```

**Response (`PredictionResponse`):**
```json
{
  "fraud_probability": 0.15,
  "is_fraud": false,
  "risk_level": "low"
}
```

**Risk Levels:**
- `low`: Probability < 30%
- `medium`: Probability < 60%
- `high`: Probability < 85%
- `critical`: Probability >= 85%

## 🤖 FluxMind AI Integration
DeepAudit is specifically designed as an **Antifraud Engine**. Within the **FluxMind AI** ecosystem, this API acts as a specialized **Tool**. 
AI Agents in FluxMind can make POST requests to `/api/v1/predict` to validate transactions dynamically, using the structured JSON response to make intelligent, data-driven financial decisions.

## 💻 Local Execution

1. Create a virtual environment and activate it.
2. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the API locally:
   ```bash
   python -m uvicorn api.main:app --reload
   ```
4. Access the Swagger UI for testing at: `http://127.0.0.1:8000/docs`

## ☁️ Deployment (Render)
This project is configured for deployment on Render. Ensure the build command points to your dependencies and the start command properly targets `uvicorn api.main:app --host 0.0.0.0 --port $PORT`.

The ML Artifacts (`fraud_model.keras` and `scaler.pkl`) must be located inside the `api/` directory so they are successfully deployed.

---
**Developed by Karina Santos**