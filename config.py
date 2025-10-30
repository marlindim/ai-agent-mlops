import os

class Config:
    ENV = os.getenv("ENV", "dev")
    MODEL_PATH = os.getenv("MODEL_PATH", "model.joblib")
    DB_HOST = os.getenv("DB_HOST", "ai-agent-db")
    DB_NAME = os.getenv("DB_NAME", "ai_agent")
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")
    DB_PORT = os.getenv("DB_PORT", "5432")
