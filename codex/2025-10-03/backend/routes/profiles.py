from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix='/profiles', tags=['profiles'])


class Profile(BaseModel):
    id: int
    display_name: str
    location: str
    bio: str
    avatar_url: str
    tags: list[str]


@router.get('/', response_model=list[Profile])
def list_profiles() -> list[Profile]:
    return [
        Profile(
            id=1,
            display_name='Nova Ember',
            location='Denver · Hybrid Alchemist',
            bio='Alchemy enthusiast infusing terpenes with tarot sessions. Seeking cosmic collaborators.',
            avatar_url='https://avatars.dicebear.com/api/avataaars/nova.svg',
            tags=['Sativa Seeker', 'Event Host', 'Psytrance']
        ),
        Profile(
            id=2,
            display_name='Lyra Mist',
            location='Los Angeles · Vaporwave DJ',
            bio='Curates midnight swim parties with terpene playlists. Looking for vibe keepers.',
            avatar_url='https://avatars.dicebear.com/api/avataaars/lyra.svg',
            tags=['DJ', 'Hybrid', 'Night Owl']
        )
    ]
