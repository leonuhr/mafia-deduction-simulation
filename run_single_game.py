from simulation.run_single_game import run_single_simulation
import json

if __name__ == "__main__":
    # Settings for v0.1 BALANCED
    result = run_single_simulation(num_players=10, num_mafia=3, num_scanners=2, seed=42)
    print("\n--- Final Suspicion Scores ---")
    for p_id, score in sorted(result["final_suspicion_scores"].items()):
        print(f"Player {p_id} ({result['player_roles'][p_id]}): {score:.2f}")
