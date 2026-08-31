import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL")
    OPENAI_TEMPERATURE: float = os.getenv("OPENAI_TEMPERATURE")
    OPENAI_TOP_P: float = os.getenv("OPENAI_TOP_P")
    OPEN_AI_EMBEDDINGS_MODEL: str = os.getenv("OPEN_AI_EMBEDDINGS_MODEL")
    DATA_RAW_DIR: Path = Path("data/raw")
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_COLLECTION: str = "medical_docs"

settings = Settings()