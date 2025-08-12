"""
Конфигурация EORA MCP Service
"""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Конфигурация приложения"""

    # OpenAI API
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # Настройки приложения
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    MAX_DOCUMENTS_PER_SEARCH: int = int(os.getenv("MAX_DOCUMENTS_PER_SEARCH", "5"))

    # Пути к данным
    DATA_DIR: Path = Path(os.getenv("DATA_DIR", "./data"))
    DOCUMENTS_FILE: Path = DATA_DIR / "eora_cases.json"

    def __post_init__(self):
        """Создаем необходимые директории"""
        self.DATA_DIR.mkdir(exist_ok=True)
