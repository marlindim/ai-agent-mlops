# ai-agent-mlops
AI-powered content moderation and workflow automation using FastAPI, n8n, and Docker.
# 🤖 AI Agent MLOps Workflow

This project implements an **AI Agent Moderation System** designed to ingest user-generated content, analyze it using a Machine Learning model (for sentiment or toxicity classification), and take automated actions based on the results.  

It integrates **FastAPI**, **PostgreSQL**, **Docker**, and **n8n** for orchestration, automation, and monitoring.

---

## 🧩 Features

- **Content Ingestion via API or Webhook**
- **ML-based Classification** (toxicity or sentiment detection)
- **Automated Moderation Actions**
  - Flag toxic/spam content
  - Accept safe content
  - Log moderation decisions
- **Audit Logging** (stored in PostgreSQL)
- **Model Metrics Tracking**
- **Automated Testing** (using `unittest`)
- **Dockerized Application**
- **n8n Integration** for orchestration, automation, and reporting

---

## 🏗️ Architecture Overview

```text
 ┌──────────────────────────┐
 │  User / Webhook Input   │
 └────────────┬─────────────┘
              │
              ▼
      ┌───────────────┐
      │   FastAPI     │
      │  (app.py)     │
      └──────┬────────┘
             │
             ▼
  ┌────────────────────┐
  │ ML Model Logic     │
  │ (moderation_model) │
  └────────────────────┘
             │
             ▼
  ┌──────────────────────┐
  │ PostgreSQL Database  │
  │ accepted / flagged   │
  │ audit_log tables     │
  └──────────────────────┘
             │
             ▼
     ┌─────────────────┐
     │   n8n Workflow  │
     │ (Automation, DB │
     │   Metrics, Logs)│
     └─────────────────┘
⚙️ Setup Instructions
1. Clone the Repository:
git clone https://github.com/marlindim/ai-agent-mlops.git
cd ai-agent-mlops/app

2. Create and Configure .env

Create a .env file with your PostgreSQL credentials:
`DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/ai_agent

3. Run with Docker

Build and start the container:
docker build -t ai-agent-mlops .
docker run -d -p 8000:8000 --name ai-agent ai-agent-mlops

The API will be available at:
👉 http://localhost:8000

🧠 Example API Usage
Endpoint: /moderate

POST content for moderation:
curl -X POST "http://localhost:8000/moderate" \
     -H "Content-Type: application/json" \
     -d '{"text": "I love this product!"}'
Response:
{
  "text": "I love this product!",
  "classification": "accepted",
  "confidence": 0.92
}


🧪 Automated Testing

Tests are written using Python’s built-in unittest framework.

Run tests with:
python3 -m unittest test_moderation.py


This verifies:

Model classification logic

Database interactions

Logging and error handling


🗄️ PostgreSQL Tables
Table	Description
accepted	Stores safe content
flagged	Stores toxic/spam content
moderation_queue	Holds pending moderation requests
audit_log	Tracks moderation actions
model_metrics	Stores performance metrics (accuracy, precision, recall, f1)


🔄 n8n Workflow Integration

In n8n, this workflow:

Receives content from FastAPI or a webhook.

Sends it to the moderation API.

Inserts results into PostgreSQL.

Tracks model metrics in model_metrics table.

Sends notifications or takes further actions.



🐳 Dockerfile Summary:
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]


🧾 Logging & Error Handling

All key operations (moderation, DB writes, model actions) are logged to both:

The console

The PostgreSQL audit_log table

Errors are gracefully caught and logged for debugging.



📈 Future Improvements

Integrate CI/CD for automatic testing

Add model retraining and drift detection

Integrate Grafana dashboards for monitoring


👨‍💻 Author

Austin Okeke
 Junior Cybersecurity Analyst & Linux System admin.


