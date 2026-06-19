import os
from dotenv import load_dotenv

load_dotenv()

TOPIC = os.getenv("TOPIC") or ""
HOST = os.getenv("HOST") or "localhost"
PORT = os.getenv(int("PORT")) or 5432
DATABASE_NAME = os.getenv("DATABASE_NAME") or ""
DATABASE_USER = os.getenv("DATABASE_USER") or "postgres"
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD") or "postgres"
