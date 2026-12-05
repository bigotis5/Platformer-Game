# KING OF PLATFORMS
A 2D multiplayer platformer fighting game where players can pick from a variety of fighters and battle against their friends
## Authors: 
Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
## How to Install and Run
- Install pygame-ce, pandas, and pytest: python3 -m pip install pygame-ce pandas pytest
- Download Repository
- In the project folder, run: python3 main.py
- To run the tests, in the project folder run: python3 -m pytest
## Controls
- The game is played using keyboard controls:
- **PLAYER 1:** Move left (A), Move Right (D), Jump (W), Drop down (S), Attack (F)
- **PLAYER 2:** Move left (Left Arrow), Move Right (Right Arrow), Jump (Up Arrow), Drop down (Down Arrow), Attack (Right Shift)
- Press jump twice to double jump
- Press Tab on the character select screen to open settings (change map, background, and language)
## How to Play
- Select Fighters
- The first player to fall off screen loses
- The game over screen shows the winner's wins, win rate, and the fighter with the most wins
- Click "Match History" on the character select screen to see the last 10 matches, then click "Back" to return
## NOTE FOR SYSTEM
Pygame is not compatible with Python 3.14 and requires pygame-ce
## Requirements
- pygame-ce
- pandas
- pytest
