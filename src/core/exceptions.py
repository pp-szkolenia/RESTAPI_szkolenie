from typing import Any


class DuplicateRecordError(Exception):
    def __init__(self, entity: str, field: str, value: Any):
        super().__init__(f"{entity} with {field} '{value}' already exists")
