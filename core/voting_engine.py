import random
from typing import List, Dict, Optional
from core.models import Player

def generate_votes(voters: List[Player], all_players: List[Player], rng: random.Random) -> Dict[int, int]:
    """
    Each living player votes for the living player (excluding self) with highest suspicion score.
    If tie for highest suspicion: choose randomly among tied.
    Returns: {voter_id: target_id}
    """
    votes = {}
    living_players = [p for p in all_players if p.alive]
    
    for voter in voters:
        if not voter.alive:
            continue
            
        candidates = [p for p in living_players if p.id != voter.id]
        if not candidates:
            continue
            
        # Find max suspicion score among candidates
        max_score = max(p.suspicion_score for p in candidates)
        top_candidates = [p for p in candidates if p.suspicion_score == max_score]
        
        # Tie-breaking
        target = rng.choice(top_candidates)
        votes[voter.id] = target.id
        
    return votes

def resolve_elimination(votes: Dict[int, int], rng: random.Random) -> Optional[int]:
    """
    Eliminate player with most votes.
    If tie in vote count: choose randomly among tied.
    Returns: player_id of eliminated player
    """
    if not votes:
        return None
        
    vote_counts: Dict[int, int] = {}
    for target_id in votes.values():
        vote_counts[target_id] = vote_counts.get(target_id, 0) + 1
        
    max_votes = max(vote_counts.values())
    most_voted = [p_id for p_id, count in vote_counts.items() if count == max_votes]
    
    # Tie-breaking
    return rng.choice(most_voted)

def get_vote_count_for_player(votes: Dict[int, int], player_id: int) -> int:
    return list(votes.values()).count(player_id)
