from RPS_game import play, quincy, abbey, kris, mrugesh
from RPS import player
import test_module  # Assuming test_module.py exists in your project

# Function to run and print results for a single bot
def test_against_bot(bot, bot_name, num_games=1000):
    wins = play(player, bot, num_games)
    win_rate = (wins / num_games) * 100
    print(f"Player vs {bot_name}: {wins}/{num_games} ({win_rate:.1f}%)")
    return win_rate > 60

# Run tests against all bots
print("Running tests...\n")

passed_all = True

# Test vs Quincy
if not test_against_bot(quincy, "quincy"):
    passed_all = False

# Test vs Abbey
if not test_against_bot(abbey, "abbey"):
    passed_all = False

# Test vs Kris
if not test_against_bot(kris, "kris"):
    passed_all = False

# Test vs Mrugesh
if not test_against_bot(mrugesh, "mrugesh"):
    passed_all = False

if passed_all:
    print("\nAll tests passed! Your player beats all bots with >60% win rate.")
else:
    print("\nSome tests failed. Check your RPS.py code.")

# Uncomment the line below to run the official unit tests from test_module.py
# test_module.test(player)