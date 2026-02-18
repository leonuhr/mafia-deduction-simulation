import json
from core.models import GameConfig
from core.game_engine import MafiaEngine
from simulation.run_batch import run_batch_simulation

def test_determinism():
    print("Testing Determinism...")
    config1 = GameConfig(num_players=10, num_mafia=3, num_scanners=2, random_seed=123)
    res1 = MafiaEngine(config1).run_game()
    
    config2 = GameConfig(num_players=10, num_mafia=3, num_scanners=2, random_seed=123)
    res2 = MafiaEngine(config2).run_game()
    
    assert res1.winner == res2.winner
    assert res1.total_days == res2.total_days
    assert res1.final_suspicion_scores == res2.final_suspicion_scores
    assert res1.elimination_log == res2.elimination_log
    print("✓ Determinism test passed.")

def test_scanners_v01():
    print("Testing Scanner Mechanics v0.1...")
    config = GameConfig(num_players=10, num_mafia=3, num_scanners=2, random_seed=42)
    engine = MafiaEngine(config)
    
    # Assert scanner count
    scanners = [p for p in engine.players if p.is_scanner]
    assert len(scanners) == 2
    for s in scanners:
        assert s.role == "town"
    
    # Assert only scanners scan (check suspicion scores after one night)
    engine.run_night_phase()
    scanned_players = [p for p in engine.players if p.suspicion_score != 0]
    # Each scanner scans once. Max 2 players scanned.
    assert len(scanned_players) <= 2
    
    print("✓ Scanner mechanics test passed.")

def test_precision_metric_logic():
    print("Testing Precision Metric Logic...")
    # Manual trace for 1 small game
    config = GameConfig(num_players=4, num_mafia=1, num_scanners=1, random_seed=1)
    engine = MafiaEngine(config)
    res = engine.run_game()
    
    # Compute manual precision at top
    total_correct = 0
    total_days = 0
    for day, scores in res.suspicion_history.items():
        total_days += 1
        eliminated_before = [log["player_id"] for log in res.elimination_log if log["day"] < day]
        living_scores = {p_id: s for p_id, s in scores.items() if p_id not in eliminated_before}
        max_s = max(living_scores.values())
        top_ids = [p_id for p_id, s in living_scores.items() if s == max_s]
        top_id = min(top_ids)
        if res.player_roles[top_id] == "mafia":
            total_correct += 1
    
    manual_precision = total_correct / total_days if total_days > 0 else 0
    
    # Run batch with 1 game to compare
    batch = run_batch_simulation(num_games=1, num_players=4, num_mafia=1, num_scanners=1, seed_start=1)
    assert abs(batch["precision_at_top"] - manual_precision) < 1e-9
    
    print("✓ Precision metric logic passed.")

def test_performance_v01():
    print("Testing Performance (1000 games < 2s)...")
    summary = run_batch_simulation(num_games=1000, num_players=10, num_mafia=3, num_scanners=2, seed_start=0)
    print(f"Execution time for 1000 games: {summary['execution_time_seconds']:.4f}s")
    assert summary['execution_time_seconds'] < 2.0
    print("✓ Performance test passed.")

if __name__ == "__main__":
    test_determinism()
    test_scanners_v01()
    test_precision_metric_logic()
    test_performance_v01()
    print("\nAll v0.1 tests passed!")
