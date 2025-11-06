from collections import Counter, defaultdict
import random

# Global state variables (reset between matches)
opponent_history = []
my_history = []
patterns = defaultdict(int)
last_opponent_move = ""
strategy = ""

def player(prev_play, opponent_history=[], my_history=[], patterns={}):
    global last_opponent_move, strategy
    
    # Update opponent history
    if prev_play:
        opponent_history.append(prev_play)
    else:
        # New match - reset everything
        opponent_history.clear()
        my_history.clear()
        patterns.clear()
        last_opponent_move = ""
        strategy = "startup"

    # First move
    if not opponent_history:
        guess = "R"
        my_history.append(guess)
        return guess

    # === DETECT OPPONENT STRATEGY ===
    
    # QUINCY - uses fixed patterns
    if len(opponent_history) >= 5:
        recent = "".join(opponent_history[-5:])
        quincy_patterns = [
            "RRPSR", "RRPSP", "RPSRP", "RPRSP", "RSPRP"
        ]
        if any(recent.endswith(p[-4:]) for p in quincy_patterns):
            strategy = "quincy"
    
    # ABBEY - copies our last move
    if len(opponent_history) >= 3 and len(my_history) >= 2:
        if opponent_history[-1] == my_history[-2]:
            strategy = "abbey"
    
    # KRIS - always beats our last move
    if len(opponent_history) >= 2 and len(my_history) >= 2:
        beat_my_last = {"R": "P", "P": "S", "S": "R"}
        if opponent_history[-1] == beat_my_last.get(my_history[-2], ""):
            strategy = "kris"
    
    # MRUGESH - has position-based favorites
    if len(opponent_history) > 50:
        turn = len(opponent_history)
        if turn in [i for i in range(turn-10, turn)]:
            strategy = "mrugesh"

    # === CHOOSE COUNTER STRATEGY ===
    guess = "R"
    
    if strategy == "quincy":
        # Predict Quincy's next move from known cycles
        cycles = [
            ["R","P","P","S","R"],
            ["R","P","P","S","P"],
            ["R","P","S","R","P"],
            ["R","S","P","R","S"]
        ]
        for cycle in cycles:
            if opponent_history[-len(cycle):] == cycle:
                guess = {"R":"P", "P":"S", "S":"R"}[cycle[len(opponent_history) % len(cycle)]]
                break
                
    elif strategy == "abbey":
        # They copy our last → we play what beats what they will copy
        guess = {"R":"P", "P":"S", "S":"R"}[my_history[-1]]
        
    elif strategy == "kris":
        # They beat our last → we play what beats what they play to beat us
        # (double counter)
        beat = {"R":"P", "P":"S", "S":"R"}
        guess = beat[beat[my_history[-1]]]
        
    elif strategy == "mrugesh":
        # Find most common move in this position
        turn = len(opponent_history)
        counts = Counter(opponent_history[i] for i in range(turn) if (i+1) % 10 == turn % 10)
        if counts:
            most_common = counts.most_common(1)[0][0]
            guess = {"R":"P", "P":"S", "S":"R"}[most_common]
    
    else:
        # Fallback: beat their most frequent move
        most_common = Counter(opponent_history).most_common(1)[0][0]
        guess = {"R":"P", "P":"S", "S":"R"}[most_common]

    # Add some randomness to avoid being predictable
    if random.random() < 0.05:
        guess = random.choice(["R", "P", "S"])

    my_history.append(guess)
    last_opponent_move = prev_play
    return guess