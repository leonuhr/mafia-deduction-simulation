from typing import List, Dict, Any
from core.models import Player

class GameLogger:
    def __init__(self):
        self.elimination_log: List[Dict[str, Any]] = []
        self.suspicion_history: Dict[int, Dict[int, float]] = {}

    def log_elimination(self, day: int, player_id: int, role: str, votes: int):
        self.elimination_log.append({
            "day": day,
            "player_id": player_id,
            "role": role,
            "votes": votes
        })

    def log_suspicion_snapshot(self, day: int, players: List[Player]):
        self.suspicion_history[day] = {p.id: p.suspicion_score for p in players}

    def get_logs(self) -> Dict[str, Any]:
        return {
            "elimination_log": self.elimination_log,
            "suspicion_history": self.suspicion_history
        }
