from typing import Any

from ..config import get_settings


def create_checkout_session(tier: str) -> dict[str, Any]:
    settings = get_settings()
    return {
        'id': 'cs_test_placeholder',
        'tier': tier,
        'currency': 'usd',
        'amount': 2499,
        'publishable_key_hint': settings.stripe_api_key[:6] + '…'
    }
