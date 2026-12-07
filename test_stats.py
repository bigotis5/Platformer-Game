#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 12/5/26
#Description: pytest tests for the Stats class

import os
import stats
from stats import Stats

# Save test matches to a separate file
TEST_FILE = "test_history.csv"
stats.HISTORY_FILE = TEST_FILE

# Delete the test file and make a new, empty Stats
def fresh_stats():
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)
    return Stats()

# Checks that wins() counts each character's wins correctly
def test_wins():

    match_stats = fresh_stats()
    match_stats.add_match("knight", "tank")
    match_stats.add_match("knight", "ninja")
    match_stats.add_match("ninja", "brawler")
    match_stats.add_match("brawler", "sniper")
    match_stats.add_match("sniper", "tank")

    assert match_stats.wins("knight") == 2
    assert match_stats.wins("ninja") == 1
    assert match_stats.wins("brawler") == 1
    assert match_stats.wins("sniper") == 1
    assert match_stats.wins("tank") == 0

# Checks that win_rate is wins divided by total matches, as a percent
def test_win_rate():

    match_stats = fresh_stats()
    match_stats.add_match("knight", "tank")
    match_stats.add_match("tank", "knight")
    match_stats.add_match("brawler", "ninja")

    assert match_stats.win_rate("knight") == 50.0
    assert match_stats.win_rate("tank") == 50.0
    assert match_stats.win_rate("brawler") == 100.0
    assert match_stats.win_rate("ninja") == 0.0

    # A character who never played has a 0% win rate
    assert match_stats.win_rate("sniper") == 0.0

# Checks that top_character() returns the character that currently has the most amount of wins
def test_top_character():

    match_stats = fresh_stats()
    match_stats.add_match("knight", "tank")
    match_stats.add_match("knight", "ninja")
    match_stats.add_match("brawler", "sniper")
    match_stats.add_match("knight", "brawler")

    assert match_stats.top_character() == "knight"

# Checks that top_character() returns None when no matches have been played, instead of crashing
def test_top_character_empty():

    match_stats = fresh_stats()

    assert match_stats.top_character() is None

# Checks that match history is correctly saved and loaded from the CSV file that holds the data, data won't
# disappear when program is closed and opened again
def test_load_saved_history():

    match_stats = fresh_stats()
    match_stats.add_match("knight", "tank")
    match_stats.add_match("ninja", "brawler")

    # Create another Stats object with the same CSV file, but to read it this time, counting how many wins
    # each character has
    new_stats = Stats()

    assert new_stats.wins("knight") == 1
    assert new_stats.wins("ninja") == 1
    assert new_stats.wins("tank") == 0
    assert len(new_stats.history) == 2
