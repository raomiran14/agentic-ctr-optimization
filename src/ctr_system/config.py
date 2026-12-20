"""Environment-based configuration (12-factor). No secrets in code."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    database_url: str = os.getenv("DATABASE_URL", "")
    llm_model: str = os.getenv("LLM_MODEL", "gpt-4o-mini")
    max_llm_calls_per_run: int = int(os.getenv("MAX_LLM_CALLS_PER_RUN", "20"))
    max_tokens_per_run: int = int(os.getenv("MAX_TOKENS_PER_RUN", "50000"))


settings = Settings()
