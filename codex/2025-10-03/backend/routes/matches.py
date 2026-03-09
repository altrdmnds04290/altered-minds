from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix='/matches', tags=['matches'])


class Match(BaseModel):
    id: int
    user_a_id: int
    user_b_id: int
    compatibility_score: float


@router.get('/', response_model=list[Match])
def list_matches() -> list[Match]:
    return [
        Match(id=101, user_a_id=1, user_b_id=2, compatibility_score=92.0),
        Match(id=102, user_a_id=1, user_b_id=3, compatibility_score=87.5)
    ]
