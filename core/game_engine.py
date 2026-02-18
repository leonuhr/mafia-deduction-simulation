import random
from typing import List, Dict, Optional, Any
from core.models import Player, GameConfig, GameResult
from core.logger import GameLogger
from core.suspicion_model import perform_scan, update_suspicion
from core.voting_engine import generate_votes, resolve_elimination, get_vote_count_for_player

class MafiaEngine:
    def __init__(self, config: GameConfig):
        self.config = config
        self.logger = GameLogger()
        self.day_number = 1
        self.rng = random.Random(config.random_seed)
        self.players: List[Player] = []
        self._initialize_game()

    def _initialize_game(self):
        # 1. Assign roles
        player_ids = list(range(self.config.num_players))
        mafia_ids = self.rng.sample(player_ids, self.config.num_mafia)
        
        town_players = []
        for p_id in player_ids:
            role = "mafia" if p_id in mafia_ids else "town"
            player = Player(id=p_id, role=role)
            self.players.append(player)
            if role == "town":
                town_players.append(player)

        # 2. Limit town scanners
        if self.config.num_scanners > len(town_players):
            raise ValueError(f"num_scanners ({self.config.num_scanners}) cannot exceed number of town players ({len(town_players)})")
        
        scanners = self.rng.sample(town_players, self.config.num_scanners)
        for s in scanners:
            s.is_scanner = True

    def get_living_players(self) -> List[Player]:
        return [p for p in self.players if p.alive]

    def get_living_town(self) -> List[Player]:
        return [p for p in self.players if p.alive and p.role == "town"]

    def get_living_mafia(self) -> List[Player]:
        return [p for p in self.players if p.alive and p.role == "mafia"]

    def get_living_scanners(self) -> List[Player]:
        return [p for p in self.players if p.alive and p.is_scanner]

    def check_victory(self) -> Optional[str]:
        mafia_alive = len(self.get_living_mafia())
        town_alive = len(self.get_living_town())
        
        if mafia_alive == 0:
            return "town"
        if mafia_alive >= town_alive:
            return "mafia"
        return None

    def run_night_phase(self):
        # 1. Mafia choose random living town target
        living_town = self.get_living_town()
        if living_town:
            target = self.rng.choice(living_town)
            # 2. Target is immediately marked dead
            target.alive = False

        # 3. Only designated town scanners perform ONE scan
        # Mafia do NOT scan.
        living_scanners = self.get_living_scanners()
        living_players = self.get_living_players()
        
        for scanner in living_scanners:
            # Cannot scan self. Must scan a living player.
            candidates = [p for p in living_players if p.id != scanner.id]
            if not candidates:
                continue
                
            scan_target = self.rng.choice(candidates)
            scan_value = perform_scan(scan_target.role, self.rng)
            # 5. Suspicion update rule
            update_suspicion(self.players, scan_target.id, scan_value)

    def run_day_phase(self):
        # 1. Snapshot suspicion at START of day, BEFORE voting and elimination.
        self.logger.log_suspicion_snapshot(self.day_number, self.players)

        living_players = self.get_living_players()
        if not living_players:
            return

        # 2. All living players vote
        votes = generate_votes(living_players, self.players, self.rng)
        
        # 3. Eliminate player with most votes
        eliminated_id = resolve_elimination(votes, self.rng)
        
        if eliminated_id is not None:
            eliminated_player = next(p for p in self.players if p.id == eliminated_id)
            eliminated_player.alive = False
            
            # Count votes for the eliminated player for logging
            vote_count = get_vote_count_for_player(votes, eliminated_id)
            
            # 4. Log elimination
            self.logger.log_elimination(
                day=self.day_number,
                player_id=eliminated_id,
                role=eliminated_player.role,
                votes=vote_count
            )

        # 5. Increment day counter
        self.day_number += 1

    def run_game(self) -> GameResult:
        winner = None
        while winner is None:
            # Check victory BEFORE night
            winner = self.check_victory()
            if winner: break

            self.run_night_phase()
            
            # Check victory AFTER night kill
            winner = self.check_victory()
            if winner: break
            
            self.run_day_phase()
            
            # Check victory AFTER elimination
            winner = self.check_victory()

        logs = self.logger.get_logs()
        return GameResult(
            winner=winner,
            total_days=self.day_number - 1,
            final_suspicion_scores={p.id: p.suspicion_score for p in self.players},
            player_roles={p.id: p.role for p in self.players},
            elimination_log=logs["elimination_log"],
            suspicion_history=logs["suspicion_history"],
            random_seed_used=self.config.random_seed if self.config.random_seed is not None else 0
        )
