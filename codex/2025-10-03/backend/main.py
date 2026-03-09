from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .db import Base, engine
from .routes import auth, events, matches, messages, profiles
from .services.stripe_service import create_checkout_session
from .services.soulmirror import calculate_sync_score
from .services.rag_service import fetch_suggestions

app = FastAPI(title='HighVibe API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)


@app.on_event('startup')
async def on_startup() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get('/health')
async def health() -> dict[str, str]:
    settings = get_settings()
    return {'status': 'ok', 'environment': settings.environment}


@app.post('/checkout/{tier}')
async def checkout(tier: str) -> dict[str, str | int]:
    session = create_checkout_session(tier)
    return {'checkout_id': session['id'], 'amount': session['amount'], 'currency': session['currency']}


@app.get('/soulmirror/sync')
async def soulmirror_sync(aura_a: int = 80, aura_b: int = 75) -> dict[str, int]:
    return calculate_sync_score(aura_a, aura_b)


@app.get('/ai/suggestions')
async def ai_suggestions(prompt: str = 'Plan the perfect HighVibe date'):  # pragma: no cover - demo endpoint
    return await fetch_suggestions(prompt)


app.include_router(auth.router)
app.include_router(profiles.router)
app.include_router(matches.router)
app.include_router(messages.router)
app.include_router(events.router)
