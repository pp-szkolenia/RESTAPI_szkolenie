# Zadania


## 1. Pierwsze endpointy: GET all i POST z modelami requestów Pydantic

- Dodaj model `TaskCreate` w `models/tasks/requests.py`: `title: str`, `priority: int | None`,
  `is_completed: bool` (domyślnie `False`), `due_date: date | None`, `owner_id: int | None`
  (zadanie może nie mieć właściciela).
- Utwórz router `routers/tasks.py` i podepnij go w `main.py`.
- `GET /tasks` zwraca `count` i `result`. Dane są gotowe w `data.py`.
- `POST /tasks` (201) nadaje `task_id` i `created_at`, zwraca `message` i `details`.

## 2. Dodanie GET po id i błędów 404 z HTTPException

- Dodaj `GET /tasks/{task_id}`, który zwraca zadanie w polu `result`.
- Gdy zadanie nie istnieje, rzuć `HTTPException` z kodem 404 i czytelnym `detail`.

## 3. Dodanie endpointów do tworzenia wielu rekordów naraz

- Dodaj `POST /tasks/bulk` (201), który przyjmuje `list[TaskCreate]`.
- Nadaj kolejne `task_id`. W odpowiedzi zwróć `message`, `count` i `details`.

## 4. Podział logiki na kontrolery i use case'y

- Przenieś logikę użytkowników do `use_cases/users/`: jeden plik na operację
  (`list_users`, `get_user`, `create_user`, `create_users_bulk`), wspólne funkcje
  (`get_user_or_raise`, `next_user_id`) w `_shared.py`.
- Utwórz `UsersController` w `controllers/users_controller.py`. Wywołuje use case'y, buduje
  odpowiedzi i pilnuje, by nie zawierały hasła.
- W routerze zostaw tylko definicje endpointów i wstrzyknięcie kontrolera przez `Depends`.
- Działanie API nie może się zmienić.

## 5. Dodanie endpointów PUT, PATCH i DELETE

- Dodaj modele `UserReplace` i `UserPatch` (w `UserPatch` wszystkie pola opcjonalne), oba
  dziedziczące po `UserCreate`.
- `PUT /users/{user_id}` podmienia cały rekord i zwraca `message` oraz `new_value`.
- `PATCH /users/{user_id}` zmienia tylko przesłane pola (`exclude_unset=True`) i dodatkowo
  zwraca ich listę w `updated_fields`.
- `DELETE /users/{user_id}` (204) usuwa użytkownika razem z jego zadaniami.
- Każda operacja to osobny use case, metoda kontrolera i endpoint. Brak użytkownika to 404.

## 6. Dodanie modeli response'ów

- W `models/tasks/responses.py` utwórz `TaskResponse` (z `from_attributes=True`) oraz
  `GetSingleTaskResponse`, `GetAllTasksResponse`, `PostTaskResponse`, `PostTasksBulkResponse`,
  `PutTaskResponse` i `PatchTaskResponse`.
- Use case'y zwracają `TaskResponse`, a kontroler składa z niego pełną odpowiedź.
- Ustaw `response_model` na endpointach zwracających dane.
- Ogranicz `task_id` w ścieżce do liczb dodatnich (`Path(gt=0)`).

## 7. Dodanie logowania requestów

- W use case'ach zadań, które modyfikują dane (create, bulk, replace, patch, delete),
  utwórz logger modułu.
- Po udanej operacji zapisz wpis `DEBUG` z id zadania (w bulk: z liczbą zadań, w patch:
  także z nazwami zmienionych pól).

## 8. Dodanie modeli SQLAlchemy, konfiguracji i konektora bazy danych

- Dodaj model ORM `Task` w `db/models/tasks.py`, zgodny z `sql/schema.sql`.
- Dodaj walidację do modeli requestów: `title` 1–50 znaków, `priority` 1–5, `owner_id` > 0
  (nadal opcjonalne).
- `TaskPatch` wymaga co najmniej jednego pola (`model_validator`).
- `POST /tasks/bulk` przyjmuje od 1 do `config["api"]["max_bulk_size"]` elementów.

## 9. Podpięcie use case'ów do bazy danych

- Przepisz use case'y zadań z listy w pamięci na `DBConnector`. Konektor wstrzyknij do
  kontrolera przez `Depends(get_db_connector)`.
- Brak zadania nadal zgłaszaj przez `HTTPException` z kodem 404.
- W bulk zapisz całą paczkę jednym wywołaniem `insert_many`.

## 10. Dodanie filtrowania do endpointów listujących

- Dodaj model `TaskFilters`: `is_completed`, `owner_id`, `min_priority`, `max_priority`,
  `title_contains` (wszystkie opcjonalne, z walidacją zakresów).
- Podłącz go do `GET /tasks` przez `Depends()`, aby pola stały się parametrami query.
- Zbuduj warunki SQLAlchemy w `_shared.py` (`build_task_conditions`). Filtrować ma baza;
  tytuł szukany jest po fragmencie, bez względu na wielkość liter.

## 11. Dodanie sortowania i paginacji do endpointów listujących

- `TaskFilters` ma dziedziczyć po `SortParams` (`sort_order`, `limit`, `offset`).
- Dodaj `sort_by` jako `Literal`: `task_id`, `title`, `priority`, `due_date`, `created_at`.
- W `list_tasks` użyj `build_order_by` i przekaż `order_by`, `limit` i `offset` do `get_many`.

## 12. Dodanie testów API

- Napisz testy użytkowników w `tests/users/`: fixture `new_user` w `conftest.py` oraz
  `test_read.py`, `test_create.py`, `test_bulk.py`, `test_update.py`, `test_delete.py`.
- Sprawdź udane scenariusze i błędy 404 i 422, brak hasła w odpowiedziach oraz
  usuwanie zadań razem z użytkownikiem.
- Uruchomienie: `uv sync --group tests`, następnie `uv run pytest`.