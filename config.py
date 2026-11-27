import os


class Config:
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "local-development-only-change-before-sharing")
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
    DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    OLLAMA_BASE_URL = os.getenv(
        "OLLAMA_BASE_URL", "http://127.0.0.1:11434"
    ).rstrip("/")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b")
    OLLAMA_TIMEOUT = max(30, int(os.getenv("OLLAMA_TIMEOUT", "180")))
