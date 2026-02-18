import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import time
from typing import List, Dict, Any
from core.models import GameConfig
from core.game_engine import MafiaEngine

def run_batch_simulation(num_games: int, num_players: int, num_mafia: int, num_scanners: int, seed_start: int = 0):
    start_time = time.time()
    results = []
    
    for i in range(num_games):
        seed = seed_start + i
        config = GameConfig(
            num_players=num_players, 
            num_mafia=num_mafia, 
            num_scanners=num_scanners, 
            random_seed=seed
        )
        engine = MafiaEngine(config)
        results.append(engine.run_game())
        
    duration = time.time() - start_time
    
    # Aggregate metrics
    mafia_wins = sum(1 for r in results if r.winner == "mafia")
    mafia_win_rate = mafia_wins / num_games
    avg_game_length = sum(r.total_days for r in results) / num_games
    
    total_mafia_suspicion = 0.0
    total_town_suspicion = 0.0
    mafia_count = 0
    town_count = 0
    
    total_correct_days = 0
    total_days_observed = 0
    
    for r in results:
        # Precision at top calculation
        # Rule: Snap suspicion at START of day, BEFORE voting and elimination.
        # Rule: Consider ONLY players alive at START of voting.
        # Rule: Identify player with highest suspicion. Tie: highest suspicion, then lowest player id.
        for day, scores in r.suspicion_history.items():
            total_days_observed += 1
            
            # Who was alive at start of this day's voting?
            # Players eliminated on PREVIOUS days (day < current_day) are dead.
            eliminated_before = [log["player_id"] for log in r.elimination_log if log["day"] < day]
            
            living_scores = {p_id: score for p_id, score in scores.items() if p_id not in eliminated_before}
            
            if living_scores:
                max_score = max(living_scores.values())
                # Highest suspicion, then lowest player id
                top_players = [p_id for p_id, s in living_scores.items() if s == max_score]
                top_player_id = min(top_players)
                
                if r.player_roles[top_player_id] == "mafia":
                    total_correct_days += 1
        
        # Final suspicion metrics (at end of game)
        for p_id, score in r.final_suspicion_scores.items():
            role = r.player_roles[p_id]
            if role == "mafia":
                total_mafia_suspicion += score
                mafia_count += 1
            else:
                total_town_suspicion += score
                town_count += 1
                
    precision_at_top = total_correct_days / total_days_observed if total_days_observed > 0 else 0.0
    avg_final_mafia_suspicion = total_mafia_suspicion / mafia_count if mafia_count > 0 else 0.0
    avg_final_town_suspicion = total_town_suspicion / town_count if town_count > 0 else 0.0

    summary = {
        "mafia_win_rate": mafia_win_rate,
        "average_game_length": avg_game_length,
        "average_final_mafia_suspicion": avg_final_mafia_suspicion,
        "average_final_town_suspicion": avg_final_town_suspicion,
        "precision_at_top": precision_at_top,
        "execution_time_seconds": duration,
        "num_games": num_games
    }
    
    return summary

if __name__ == "__main__":
    import json
    # Updated default configuration for v0.1 BALANCED
    num_games = 1000
    summary = run_batch_simulation(
        num_games=num_games, 
        num_players=10, 
        num_mafia=3, 
        num_scanners=2, 
        seed_start=0
    )
    print(f"Batch Simulation Results ({num_games} games, v0.1 Balanced):")
    print(json.dumps(summary, indent=4))
