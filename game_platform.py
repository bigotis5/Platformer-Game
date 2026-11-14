#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Description: Make a platform for the platformer game.

import pygame

def draw_platforms(screen):

    # Draw platforms
    pygame.draw.rect(screen, (0, 150, 0),
                     (100, 450, 800, 30))
    pygame.draw.rect(screen, (0, 150, 0),
                     (160, 300, 175, 30))
    pygame.draw.rect(screen, (0, 150, 0),
                     (665, 300, 175, 30))
    pygame.draw.rect(screen, (0, 150, 0),
                     (412.5, 190, 175, 30))

# Could make more variables in the future in this code with those maps Hugh found
