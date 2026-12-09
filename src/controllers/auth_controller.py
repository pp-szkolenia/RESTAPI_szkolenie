from db.db_connector import DBConnector
from models import LoginRequest, TokenResponse
from use_cases.auth.login import login as login


class AuthController:
    def __init__(self, connector: DBConnector) -> None:
        self._connector: DBConnector = connector

    async def login(self, credentials: LoginRequest) -> TokenResponse:
        access_token: str = await login(self._connector, credentials)
        return TokenResponse(access_token=access_token, token_type="bearer")
