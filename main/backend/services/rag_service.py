from typing import Any

import httpx

from ..config import get_settings


async def fetch_suggestions(prompt: str) -> dict[str, Any]:
    settings = get_settings()
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            response = await client.post(settings.rag_endpoint, json={'prompt': prompt})
            response.raise_for_status()
            return response.json()
        except Exception:
            return {
                'source': 'offline-demo',
                'suggestions': [
                    'Host a terpene pairing picnic with a curated playlist.',
                    'Co-create a meme drop celebrating your shared strain.']
            }
