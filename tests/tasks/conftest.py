import pytest


@pytest.fixture
def new_task() -> dict:
    return {
        "title": "Przykładowe zadania",
        "priority": 2,
        "owner_id": 1
    }
