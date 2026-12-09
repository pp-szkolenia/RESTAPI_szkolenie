import asyncio
import os
from collections.abc import Iterator
from pathlib import Path

import asyncpg
import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

from db.models.base import get_session
from main import app

load_dotenv()

TEST_DB_NAME = "test_task_manager"
SQL_DIR: Path = Path(__file__).resolve().parents[1] / "sql"


def _connection_string(db_name: str = TEST_DB_NAME) -> str:
    user = os.environ["POSTGRES_USER"]
    password = os.environ["POSTGRES_PASSWORD"]
    host = os.environ["POSTGRES_HOST"]
    port = os.environ["POSTGRES_PORT"]
    return f"postgresql://{user}:{password}@{host}:{port}/{db_name}"


test_engine = create_async_engine(_connection_string(), poolclass=NullPool)
test_session_factory = async_sessionmaker(test_engine, expire_on_commit=False)


async def _create_test_database() -> None:
    connection = await asyncpg.connect(_connection_string(os.environ["POSTGRES_DB"]))
    try:
        exists = await connection.fetchval(
            "SELECT 1 FROM pg_database WHERE datname = $1", TEST_DB_NAME
        )
        if not exists:
            await connection.execute(f'CREATE DATABASE "{TEST_DB_NAME}"')
    finally:
        await connection.close()


async def _run_sql_file(file_name: str) -> None:
    connection = await asyncpg.connect(_connection_string())
    try:
        await connection.execute((SQL_DIR / file_name).read_text(encoding="utf-8"))
    finally:
        await connection.close()


async def _reset_data() -> None:
    await _run_sql_file("create_tables.sql")


@pytest.fixture(scope="session", autouse=True)
def test_database() -> None:
    try:
        asyncio.run(_create_test_database())
    except OSError as error:
        pytest.skip(f"Baza nie odpowiada ({error}) — uruchom `docker compose up -d postgres`")


@pytest.fixture
def client() -> Iterator[TestClient]:
    asyncio.run(_reset_data())

    async def get_test_session():
        async with test_session_factory() as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
