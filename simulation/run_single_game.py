import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import json
import random
from core.models import GameConfig
from core.game_engine import MafiaEngine

def run_single_simulation(num_players: int = 10, num_mafia: int = 3, num_scanners: int = 2, seed: int = None):
    if seed is None:
        seed = random.randint(0, 1000000)

    config = GameConfig(
        num_players=num_players, 
        num_mafia=num_mafia, 
        num_scanners=num_scanners, 
        random_seed=seed
    )
    engine = MafiaEngine(config)
    result = engine.run_game()

    print(f"Game Finished!")
    print(f"Winner: {result.winner}")
    print(f"Total Days: {result.total_days}")
    print(f"Random Seed Used: {result.random_seed_used}")
    
    return {
        "winner": result.winner,
        "total_days": result.total_days,
        "final_suspicion_scores": result.final_suspicion_scores,
        "player_roles": result.player_roles,
        "elimination_log": result.elimination_log,
        "suspicion_history": result.suspicion_history,
        "random_seed_used": result.random_seed_used
    }

if __name__ == "__main__":
    res = run_single_simulation()
