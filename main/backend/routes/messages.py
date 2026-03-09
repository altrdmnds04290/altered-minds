from datetime import datetime

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix='/messages', tags=['messages'])


class Message(BaseModel):
    id: int
    match_id: int
    sender_id: int
    body: str
    created_at: datetime


@router.get('/{match_id}', response_model=list[Message])
def get_messages(match_id: int) -> list[Message]:
    now = datetime.utcnow()
    return [
        Message(id=1, match_id=match_id, sender_id=match_id, body='Hey, ready for tonight’s ritual?', created_at=now),
        Message(id=2, match_id=match_id, sender_id=1, body='Always. Bringing the terpene flight.', created_at=now)
    ]
