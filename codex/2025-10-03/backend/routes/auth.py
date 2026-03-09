from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix='/auth', tags=['auth'])


class LoginRequest(BaseModel):
    email: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = 'bearer'


@router.post('/login', response_model=LoginResponse)
def login(payload: LoginRequest) -> LoginResponse:
    token = f"demo-token-for-{payload.email}"
    return LoginResponse(access_token=token)
