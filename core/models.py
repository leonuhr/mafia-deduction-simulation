from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any

@dataclass
class Player:
    id: int
    role: str  # "town" | "mafia"
    alive: bool = True
    suspicion_score: float = 0.0
    is_scanner: bool = False

@dataclass
class GameConfig:
    num_players: int
    num_mafia: int
    num_scanners: int
    random_seed: Optional[int] = None

@dataclass
class GameResult:
    winner: str
    total_days: int
    final_suspicion_scores: Dict[int, float]
    player_roles: Dict[int, str]
    elimination_log: List[Dict[str, Any]]
    suspicion_history: Dict[int, Dict[int, float]]
    random_seed_used: int
