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

            # Protect against crashes if a player hasn't won yet by setting them equal to None
            if "winner_player" not in self.history.columns:
                self.history["winner_player"] = None

            if "loser_player" not in self.history.columns:
                self.history["loser_player"] = None
        else:
            self.history = pd.DataFrame(columns=["winner", "loser", "winner_player","loser_player"])

    # Add one match to the table and save it
    def add_match(self, winner, loser, winner_player=None, loser_player=None):

        # Add new row at end of table
        self.history.loc[len(self.history)] = [winner, loser, winner_player, loser_player]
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

    # Count wins for each player, rather than character
    def player_wins(self, player):

            return int((self.history["winner_player"] == player).sum())

    # Calculate each player's win percentage based on the games played
    def player_win_rate(self, player):

            wins = self.player_wins(player)

            games = int(
                ((self.history["winner_player"] == player) |
                 (self.history["loser_player"] == player)).sum()
            )

            if games == 0:
                return 0.0

            return wins / games * 100

    # Find and return which player has won the most in a given session
    def top_player(self):

            p1_wins = self.player_wins("Player 1")
            p2_wins = self.player_wins("Player 2")

            if p1_wins == p2_wins:
                return None

            if p1_wins > p2_wins:
                return "Player 1"

            return "Player 2"
