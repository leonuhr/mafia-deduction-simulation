from simulation.run_batch import run_batch_simulation
import json

if __name__ == "__main__":
    num_games = 1000
    # Updated default configuration for v0.1 BALANCED
    summary = run_batch_simulation(
        num_games=num_games, 
        num_players=10, 
        num_mafia=3, 
        num_scanners=2, 
        seed_start=0
    )
    print(f"Batch Simulation Results ({num_games} games, v0.1 Balanced):")
    print(json.dumps(summary, indent=4))
