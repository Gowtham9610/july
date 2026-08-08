import os

from dotenv import load_dotenv

load_dotenv()


def get_base_url():
    env = os.getenv("ENV", "dev").upper()
    return os.getenv(f"{env}_BASE_URL")
