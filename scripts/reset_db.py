import os
from dotenv import load_dotenv
import psycopg

    
def reset_database():
    host = os.environ["POSTGRES_HOST"]
    port = os.environ["POSTGRES_PORT"]
    dbname = os.environ["POSTGRES_DB"]
    user = os.environ["POSTGRES_USER"]
    password = os.environ["POSTGRES_PASSWORD"]

    with psycopg.connect(host=host, port=port, dbname=dbname, user=user, password=password) as conn:
        with open("sql/create_tables.sql") as f:
            conn.execute(f.read())


if __name__ == "__main__":
    load_dotenv()
    reset_database()
