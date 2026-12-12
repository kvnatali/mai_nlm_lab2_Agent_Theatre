import os
from pathlib import Path
from dotenv import load_dotenv
import logging
import sys

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s-%(levelname)s %(message)s",
    stream=sys.stdout  # Перенаправляет логи в стандартный вывод (текст станет обычным)
)

class Settings:
    def __init__(self):
        self.FOLDER_ID: str = os.getenv("folder_id")
        self.API_KEY: str = os.getenv("api_key")
        self.BASE_URL: str = os.getenv("base_url")
        self.HUGGING_FACE_TOKEN: str = os.getenv("hugging_face_token")

        fields = {
            "FOLDER_ID": self.FOLDER_ID,
            "API_KEY": self.API_KEY,
            "BASE_URL": self.BASE_URL,

        }

        no_fields = [name for name, value in fields.items() if not value]

        if no_fields:
            raise ValueError(
                f"Нет переменной: {', '.join(no_fields)}"
            )

settings = Settings()
