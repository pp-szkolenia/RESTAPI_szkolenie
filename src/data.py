from datetime import date, datetime

users: list[dict] = [
    {
        "user_id": 1,
        "username": "admin",
        "email": "admin@example.com",
        "password": "admin123",
        "is_admin": True,
        "created_at": datetime(2026, 1, 1, 8, 0),
    },
    {
        "user_id": 2,
        "username": "anna",
        "email": "anna@example.com",
        "password": "anna123",
        "is_admin": False,
        "created_at": datetime(2026, 1, 2, 9, 30),
    },
    {
        "user_id": 3,
        "username": "bartek",
        "email": "bartek@example.com",
        "password": "bartek123",
        "is_admin": False,
        "created_at": datetime(2026, 1, 3, 11, 15),
    },
]

tasks: list[dict] = [
    {
        "task_id": 1,
        "title": "Przygotowac agende",
        "priority": 1,
        "is_completed": True,
        "due_date": date(2026, 9, 1),
        "owner_id": 1,
        "created_at": datetime(2026, 1, 4, 8, 0),
    },
    {
        "task_id": 2,
        "title": "Zamowic sale",
        "priority": 3,
        "is_completed": False,
        "due_date": date(2026, 9, 5),
        "owner_id": 1,
        "created_at": datetime(2026, 1, 4, 8, 5),
    },
    {
        "task_id": 3,
        "title": "Napisac przyklady",
        "priority": 2,
        "is_completed": False,
        "due_date": None,
        "owner_id": 2,
        "created_at": datetime(2026, 1, 5, 12, 0),
    },
    {
        "task_id": 4,
        "title": "Sprawdzic srodowisko",
        "priority": 2,
        "is_completed": True,
        "due_date": date(2026, 8, 30),
        "owner_id": 2,
        "created_at": datetime(2026, 1, 5, 12, 30),
    },
    {
        "task_id": 5,
        "title": "Zebrac feedback",
        "priority": 5,
        "is_completed": False,
        "due_date": None,
        "owner_id": 3,
        "created_at": datetime(2026, 1, 6, 15, 45),
    },
]
