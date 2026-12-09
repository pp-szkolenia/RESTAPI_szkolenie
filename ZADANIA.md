# Zadania

Każde zadanie odpowiada commitowi `[ZADANIE] <tytuł>`. W poprzedzającym go commicie jest to samo
rozwiązanie dla drugiej encji – wzoruj się na nim.

## 1. Pierwsze endpointy: GET all i POST z modelami requestów Pydantic

- Dodaj model `TaskCreate` w `models/tasks/requests.py`: `title: str`, `priority: int | None`,
  `is_completed: bool` (domyślnie `False`), `due_date: date | None`, `owner_id: int | None`
  (zadanie może nie mieć właściciela).
- Utwórz router `routers/tasks.py` i podepnij go w `main.py`.
- Dodaj `GET /tasks` (zwraca `count` i `result`). Dane startowe są gotowe w `data.py`.
- Dodaj `POST /tasks` (201). Endpoint nadaje `task_id` (największe istniejące + 1) i `created_at`
  (`datetime.now()`), a zwraca `message` i `details`.

## 2. Dodanie GET po id i błędów 404 z HTTPException

- Dodaj `GET /tasks/{task_id}`, który zwraca zadanie w polu `result`.
- Gdy zadanie nie istnieje, rzuć `HTTPException` z kodem 404 i `detail` w formie
  `Task with id '<id>' does not exist`.

## 3. Dodanie endpointów do tworzenia wielu rekordów naraz

- Dodaj `POST /tasks/bulk` (201), który przyjmuje `list[TaskCreate]`. Zadbaj, by ścieżka `/bulk`
  nie kolidowała z `/{task_id}`.
- Nadaj kolejne `task_id` (od największego istniejącego + 1) i `created_at`. W odpowiedzi zwróć
  `message`, `count` (liczba dodanych zadań) i `details` (lista dodanych zadań).

## 4. Podział logiki na kontrolery i use case'y

- Przenieś logikę użytkowników do `use_cases/users/`: jeden plik na operację
  (`list_users`, `get_user`, `create_user`, `create_users_bulk`), wspólne funkcje
  (`get_user_or_raise` rzucające 404, `next_user_id`) w `_shared.py`. Wyeksportuj use case'y
  w `__init__.py`.
- Utwórz `UsersController` w `controllers/users_controller.py` z metodami o tych samych nazwach.
  Wywołuje use case'y i buduje odpowiedzi (`count`, `result`, `message`, `details`). Pilnuje też,
  by odpowiedzi nie zawierały hasła.
- W routerze zostaw tylko definicje endpointów. Kontroler wstrzykuj przez `Depends(get_controller)`,
  gdzie `get_controller` to funkcja w routerze zwracająca `UsersController()`.
- Działanie API nie może się zmienić. Wzoruj się na `TasksController` i `use_cases/tasks/`.

## 5. Dodanie endpointów PUT, PATCH i DELETE

- Dodaj modele `UserReplace` i `UserPatch` (w `UserPatch` wszystkie pola opcjonalne, domyślnie
  `None`), oba dziedziczące po `UserCreate`. Wyeksportuj je w `models/__init__.py`.
- `PUT /users/{user_id}` podmienia cały rekord i zwraca `message` oraz `new_value`.
- `PATCH /users/{user_id}` zmienia tylko przesłane pola (`model_dump(exclude_unset=True)`)
  i oprócz `message` oraz `new_value` zwraca listę zmienionych pól w `updated_fields`.
- `DELETE /users/{user_id}` (204) usuwa użytkownika razem z jego zadaniami (`owner_id`
  w `data.tasks`).
- Każda operacja to osobny use case (`replace_user`, `patch_user`, `delete_user`), metoda
  kontrolera i endpoint. Odpowiedzi nie zawierają hasła. Brak użytkownika to 404.

## 6. Dodanie modeli response'ów

- W `models/tasks/responses.py` utwórz `TaskResponse` (wszystkie pola zadania łącznie z `task_id`
  i `created_at`, `from_attributes=True`) oraz `GetSingleTaskResponse` (`result`),
  `GetAllTasksResponse` (`count`, `result`), `PostTaskResponse` (`message`, `details`),
  `PostTasksBulkResponse` (`message`, `count`, `details`), `PutTaskResponse` (`message`,
  `new_value`) i `PatchTaskResponse` (`message`, `updated_fields`, `new_value`). Wyeksportuj je.
- Use case'y zostają bez zmian i nadal zwracają słowniki (w patch dodatkowo listę zmienionych
  pól). Kontroler zamienia je na `TaskResponse` (`TaskResponse.model_validate(...)`), składa
  pełne odpowiedzi i zwraca modele zamiast słowników.
- Ustaw `response_model` i typ zwracany na endpointach zwracających dane.
- Ogranicz `task_id` w ścieżce do liczb dodatnich (`Path(gt=0)`), np. jako wspólny alias
  `TaskIdPath`.

## 7. Dodanie logowania requestów

- W use case'ach zadań, które modyfikują dane (create, bulk, replace, patch, delete),
  utwórz logger modułu.
- Po udanej operacji zapisz wpis `DEBUG` z id zadania, np. `Task created: 5`, `Task replaced: 5`,
  `Task deleted: 5`. W bulk podaj liczbę zadań (`Tasks created: 3`), a w patch także nazwy
  zmienionych pól (`Task patched: 5, fields: title, priority`).

## 8. Dodanie modeli SQLAlchemy, konfiguracji i konektora bazy danych

- Dodaj model ORM `Task` w `db/models/tasks.py` (dziedziczy po `Base`), zgodny z tabelą `tasks`
  zdefiniowaną w `sql/` (typy, `nullable`, klucz obcy `owner_id` z `ondelete="CASCADE"`,
  `created_at` z `server_default=func.now()`). Wyeksportuj go w `db/models/__init__.py`.
- Dodaj walidację do modeli requestów (`Field`): `title` 1–50 znaków, `priority` 1–5, `owner_id` > 0
  (nadal opcjonalne). `TaskPatch` ma ponadto przyjmować `title` jako opcjonalny, ale z tym samym
  limitem długości.
- `TaskPatch` wymaga co najmniej jednego pola (`model_validator(mode="after")`, błąd to 422).
- `POST /tasks/bulk` przyjmuje od 1 do `max_bulk_size` elementów. Limit (10) trzymaj w
  `core/config.yml` i wczytaj przez `config` z `core.config`. Ogranicz listę przez
  `Field(min_length=..., max_length=...)`.

## 9. Podpięcie use case'ów do bazy danych

- Przepisz use case'y zadań z listy w pamięci (`data.py`) na `DBConnector`. Każdy use case
  przyjmuje konektor jako pierwszy argument i korzysta z jego metod: `get_by_id`, `get_many`,
  `insert`, `insert_many`, `update`, `delete`. Usuń `next_task_id` (id nadaje baza).
- `TasksController` dostaje konektor w `__init__` i przekazuje go do use case'ów. W routerze
  `get_controller` pobiera go przez `Depends(get_db_connector)`.
- Use case'y zwracają obiekty `Task` (zamiast słowników), a na `TaskResponse` mapuje je kontroler
  (`model_validate` działa dzięki `from_attributes=True`). `list_tasks` sortuje po `task_id`.
- Brak zadania nadal zgłaszaj przez `HTTPException` z kodem 404 (`get_task_or_raise` w `_shared.py`).
- W bulk utwórz obiekty `Task` z paczki i zapisz je jednym wywołaniem `insert_many`.

## 10. Dodanie filtrowania do endpointów listujących

- Dodaj model `TaskFilters` (w `models/tasks/requests.py`): `is_completed`, `owner_id` (> 0),
  `min_priority` i `max_priority` (1–5), `title_contains` (1–50 znaków). Wszystkie są
  opcjonalne. Wyeksportuj model.
- Podłącz go do `GET /tasks` przez `filters: Annotated[TaskFilters, Query()]`, aby pola stały się
  parametrami query, i przekaż przez kontroler do `list_tasks`.
- Zbuduj listę warunków SQLAlchemy w `_shared.py` (`build_task_conditions`, uwzględnia tylko
  podane filtry) i przekaż ją do `get_many(Task, *conditions, ...)`. Filtrować ma baza;
  `title_contains` szukaj po fragmencie, bez względu na wielkość liter (`ilike`).

## 11. Dodanie sortowania i paginacji do endpointów listujących

- `TaskFilters` ma dziedziczyć po gotowym `SortParams` z `models/common.py` (`sort_order`,
  `limit`, `offset`).
- Dodaj do `TaskFilters` pole `sort_by` jako opcjonalny `Literal`: `task_id`, `title`, `priority`,
  `due_date`, `created_at`.
- W `list_tasks` zbuduj sortowanie gotowym `build_order_by(Task, filters.sort_by,
  filters.sort_order, "task_id")` (`utils/sorting.py`; `"task_id"` to kolumna domyślna)
  i przekaż `order_by`, `limit` i `offset` do `get_many`.

## 12. Dodanie testów API

- Napisz testy użytkowników w `tests/users/`: fixture `new_user` (poprawny payload) w `conftest.py`
  oraz `test_read.py`, `test_create.py`, `test_bulk.py`, `test_update.py`, `test_delete.py`.
  Wzoruj się na `tests/tasks/`.
- Testy korzystają z gotowego fixture `client` (`tests/conftest.py`), który przed każdym testem
  przywraca dane startowe z `sql/` (3 użytkowników) w osobnej bazie `task_manager_test`.
- Sprawdź: udane scenariusze (GET, POST, bulk, PUT, PATCH, DELETE), błędy 404 (nieistniejące id)
  i 422 (np. zły e-mail), brak hasła w odpowiedziach oraz usuwanie zadań razem z użytkownikiem.

## 13. Dodanie uwierzytelniania i autoryzacji do endpointów

- Endpointy `users` wymagają tokenu, poza `POST /users`, który zostaje publiczny (rejestracja).
  W routerze dodaj parametr `actor: TokenData = Depends(get_current_user)`, przekaż go przez
  kontroler do use case'ów.
- Tylko admin może wywołać `GET /users`, `GET /users/{user_id}` i `POST /users/bulk`. Użyj
  `ensure_admin(actor)` z `core/security.py` na początku use case'u.
- `PUT`, `PATCH` i `DELETE` na `/users/{user_id}` może wywołać właściciel konta albo admin. Użyj
  `ensure_owner_or_admin(actor, user.user_id)` po pobraniu użytkownika.
- Zmiana `is_admin` w `PUT` i `PATCH` należy wyłącznie do admina, więc zwykły użytkownik nie
  może nadać sobie uprawnień.
- Brak tokenu lub zły token to 401 (robi to `get_current_user`), brak uprawnień to 403. Wzoruj
  się na use case'ach zadań z poprzedniego commita.
