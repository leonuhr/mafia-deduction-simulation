# 🕵️ Mafia Deduction Simulation Engine

A research-grade, deterministic simulation framework for social deduction mechanics. 

This engine simulates the core logic of "Mafia" (or "Werewolf") games, focusing on **noisy information gathering**, **suspicion accumulation**, and **collective decision-making**. It's designed not as a playable game, but as a laboratory for testing how different parameters (scan accuracy, scanner count, group size) affect the outcome of deduction-based systems.

---

## 📈 The Journey: From v0 to v0.1 Balanced

### Phase 1: The Foundation (v0)
The initial prototype focused on basic mechanics:
- **Night Kills**: Mafia eliminate one Town member per night.
- **Perfect Scans**: Every Town member scanned every night with high signal separation.
- **The Result**: Total Town dominance. With everyone scanning perfectly, Mafia win rates were 0%. The system was "solved" too easily.

### Phase 2: The Correction (v0.1 Balanced)
To create a meaningful simulation, we introduced "Noisy Information Theory" principles:
- **Limited Scanners**: Role differentiation. Instead of everyone scanning, only a few "Investigators" (Scanners) provide signal.
- **Weakened Noise Model**: We narrowed the gap between Mafia and Town scan values, forcing the suspicion model to work harder over more days.
- **Metric Precision**: Refined `precision_at_top` to evaluate the system's "truth-finding" ability *before* the bias of public voting kicks in.

---

## 🛠️ Technical Deep Dive

### The Suspicion Model
The engine uses an **Accumulative Evidence Algorithm**. Instead of a binary "guilty/innocent" flag, players maintain a floating-point `suspicion_score`. 
- **The Math**: `suspicion_score(t+1) = suspicion_score(t) + (scan_value - 0.5)`
- **The Rationale**: This model mimics human cognitive bias where a series of "slightly suspicious" actions (values > 0.5) eventually cross a threshold of certainty, even with individual errors (noise).

### Deterministic Tie-Breaking
Reproducibility is critical for research. In any scenario where multiple players have the same highest suspicion:
1. The engine identifies all tied candidates.
2. It selects the candidate with the **lowest Player ID**.
This ensures that two researchers running the same seed will see the *exact* same elimination sequence, preventing "lucky" runs from skewing data.

### Day/Night Lifecycle Orchestration
- **Night**: Scanners gather data. This is the **Signal Generation Phase**.
- **Pre-Voting**: The state is snapshotted. This is the **Observation Phase**.
- **Day**: The collective votes. This is the **Action Phase**.

---

## 💡 What Value Does This Add?

Beyond being a "game," this engine serves as a **Social Deduction Sandbox**. 

1. **Strategic Balancing**: For game developers, this is an automated playtester. You can determine the mathematical "breaking point" of your game's roles before ever showing it to a human.
2. **Behavioral Analysis**: By replacing the current `random` selection with Strategic AI (future work), researchers can observe how information propagates through a network of biased agents.
3. **Data Generation**: It can generate vast datasets of "deduction histories" for training specialized ML models in fraud detection or group behavior analysis.

---

## 🧪 Experiment Conclusions & Value

### What we learned
1. **The Signal-to-Noise Threshold**: Social deduction systems fail when everyone is a source of information. By limiting scanners, the "suspect pool" stays dynamic and the Mafia have a statistical fighting chance.
2. **Deterministic Emergence**: Even with randomized roles and scans, group behavior (voting) emerges as a highly predictable function of accumulated evidence.
3. **The Lagging Indicator**: Collective suspicion is a "lagging indicator." Mafia win by exploiting the time it takes for Town scanners to overcome the initial noise.

### Why this matters
This engine adds value by providing a **low-overhead sandbox for game designers and data scientists**. It allows you to answer questions like:
- *"How much accuracy does an investigator need to maintain a 50% win rate?"*
- *"Does increasing group size help the Town or the Mafia more in a noisy environment?"*
- *"Can we detect 'Mafia-like' behavior through statistical suspicion growth alone?"*

---

## 🚀 Getting Started

### Prerequisites
- Python 3.11+ (Standard Library only)

### Running a Single Game
Witness a single timeline unfold:
```bash
python3 run_single_game.py
```

### Running a Batch Experiment
Aggregate metrics across 1000 simulations:
```bash
python3 run_batch.py
```

### Running Verification
Verify the engine's integrity and determinism:
```bash
python3 verify_engine.py
```

---

## 📊 Sample v0.1 Metrics
```json
{
    "mafia_win_rate": 0.34,
    "average_game_length": 3.46,
    "precision_at_top": 0.58,
    "execution_time_seconds": 0.05
}
```
*In this configuration, Mafia win ~34% of the time, and the group's "top suspect" is actually Mafia 58% of the time.*

---

**Designed for research. Built for precision. Determinism guaranteed.**
