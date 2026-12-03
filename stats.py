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
