from fastapi import APIRouter, Depends

from controllers.auth_controller import AuthController
from db.db_connector import DBConnector, get_db_connector
from models import LoginRequest, TokenResponse

router = APIRouter(tags=["authentication"])


def get_controller(connector: DBConnector = Depends(get_db_connector)) -> AuthController:
    return AuthController(connector)


@router.post("/login", response_model=TokenResponse, description="Log in and get an access token")
async def login(
    credentials: LoginRequest,
    controller: AuthController = Depends(get_controller),
) -> TokenResponse:
    return await controller.login(credentials)
