import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from psycopg import Connection

current_file = Path(__file__).resolve()
ENV_PATH = current_file.parent.parent/'config'/'.env'

load_dotenv(dotenv_path=ENV_PATH)

def get_connection() -> Connection:
    return psycopg.connect(
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT'),
        dbname=os.getenv('DB_NAME'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PWD')
    )