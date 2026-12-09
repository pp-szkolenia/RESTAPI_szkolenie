import os
import yaml
from dotenv import load_dotenv


load_dotenv()

with open("src/core/config.yml", encoding="utf-8") as config_file:
    config: dict = yaml.safe_load(config_file)


host = os.environ["POSTGRES_HOST"]
port = os.environ["POSTGRES_PORT"]
dbname = os.environ["POSTGRES_DB"]
user = os.environ["POSTGRES_USER"]
password = os.environ["POSTGRES_PASSWORD"]

DATABASE_URL: str = f"postgresql+asyncpg://{user}:{password}@{host}:{port}/{dbname}"

JWT_SECRET_KEY: str = os.environ["JWT_SECRET_KEY"]
