from datetime import datetime, timedelta

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix='/events', tags=['events'])


class Event(BaseModel):
    id: int
    title: str
    location: str
    description: str
    starts_at: datetime


@router.get('/', response_model=list[Event])
def list_events() -> list[Event]:
    now = datetime.utcnow()
    return [
        Event(
            id=501,
            title='Glow Lounge Takeover',
            location='Denver · Secret Loft',
            description='VIP smoke lounge with live DJ, terpene pairing bar, and exclusive SoulMirror overlays.',
            starts_at=now + timedelta(hours=8)
        ),
        Event(
            id=502,
            title='Meme Forge Jam',
            location='Virtual',
            description='Collaborative meme creation sprint led by Altered Minds creators.',
            starts_at=now + timedelta(days=1)
        )
    ]
