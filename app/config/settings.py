import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_NAME = os.getenv("DB_NAME", "smartstock_db")
    DB_USER = os.getenv("DB_USER", "smartstock_user")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")