#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 12/3/26
#Description: Stats class that uses pandas to save every match result to a CSV file.

import pandas as pd
import os

# File where match results are saved
HISTORY_FILE = "match_history.csv"

# Sets up Stats class and keeps a table of every match played
class Stats:

    # Load past matches, or start an empty table
    def __init__(self):

        if os.path.exists(HISTORY_FILE) and os.path.getsize(HISTORY_FILE) > 0:
            self.history = pd.read_csv(HISTORY_FILE)
        else:
            self.history = pd.DataFrame(columns=["winner", "loser"])

    # Add one match to the table and save it
    def add_match(self, winner, loser):

        # Add new row at end of table
        self.history.loc[len(self.history)] = [winner, loser]
        # Save table to file
        self.history.to_csv(HISTORY_FILE, index=False)

    # Count how many times a character won
    def wins(self, character):

        # Count the rows where this character is the winner
        return int((self.history["winner"] == character).sum())

    # Find what percent of matches a character won
    def win_rate(self, character):

        # Count wins and losses
        wins = self.wins(character)
        losses = int((self.history["loser"] == character).sum())

        # Add them to get total matches
        games = wins + losses

        # If they haven't played, return 0
        if games == 0:
            return 0.0

        # Wins divided by total matches, as a percent
        return wins / games * 100

    # Find the character with the most wins
    def top_character(self):

        # If no matches have been played, return nothing
        if self.history.empty:
            return None

        # Count wins for each character and return the one with the most
        return self.history["winner"].value_counts().index[0]
