import random
from typing import List
from core.models import Player

def perform_scan(target_role: str, rng: random.Random) -> float:
    """
    Scan result:
        If target is mafia: sample from Uniform(0.55, 0.85)
        If target is town: sample from Uniform(0.15, 0.45)
    """
    if target_role == "mafia":
        return rng.uniform(0.55, 0.85)
    else:
        return rng.uniform(0.15, 0.45)

def update_suspicion(players: List[Player], target_id: int, scan_value: float):
    """
    Suspicion update rule:
        suspicion[target] += (scan_value - 0.5)
    """
    for player in players:
        if player.id == target_id:
            player.suspicion_score += (scan_value - 0.5)
            break
