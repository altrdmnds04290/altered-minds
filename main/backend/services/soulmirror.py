from random import randint


def calculate_sync_score(aura_a: int, aura_b: int) -> dict[str, int]:
    base_score = (aura_a + aura_b) // 2
    variance = randint(-5, 5)
    return {
        'sync_score': max(0, min(100, base_score + variance)),
        'aura_a': aura_a,
        'aura_b': aura_b
    }
