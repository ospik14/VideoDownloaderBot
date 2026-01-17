import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = f'{Path(__file__).resolve().parent.parent.parent}'
env_path = f'{BASE_DIR}/.env'

load_dotenv(dotenv_path=env_path)

MEDIA_PATH = f'{BASE_DIR}/downloads'
REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')

os.makedirs(MEDIA_PATH, exist_ok=True)