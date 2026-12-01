#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/14/26
#Description: Make a platform class for the platformer game

import pygame

# Sets up Platform class
class Platform:
    # Stores position and size
    def __init__(self, x, y, width, height, one_way=True):

        # Position and size of the platform
        self.rect = pygame.Rect(x, y, width, height)

        #True for smaller platforms players can drop through; Falso for the main platform
        self.one_way = one_way

        # Color of the platform (green)
        self.color = (0, 150, 0)

    # Draw the platform on the screen
    def draw(self, screen):

        pygame.draw.rect(screen, self.color, self.rect)

# Lists all platforms
platforms = [
    Platform(100, 450, 800, 30, one_way=False),   # Main floor
    Platform(160, 300, 175, 30, one_way=True),   # Left platform
    Platform(665, 300, 175, 30, one_way=True),   # Right platform
    Platform(412, 190, 175, 30, one_way=True)    # Top middle platform
]

# Draw every platform
def draw_platforms(screen):

    for platform in platforms:
        platform.draw(screen)
