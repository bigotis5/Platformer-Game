#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/14/26
#Description: Make a platform class for the platformer game

import pygame

# Sets up Platform class
class Platform:
    # Stores position and size
    def __init__(self, x, y, width, height):

        # Position and size of the platform
        self.rect = pygame.Rect(x, y, width, height)

        # Color of the platform (green)
        self.color = (0, 150, 0)

    # Draw the platform on the screen
    def draw(self, screen):

        pygame.draw.rect(screen, self.color, self.rect)

# Lists all platforms
platforms = [
    Platform(100, 450, 800, 30),   # Main floor
    Platform(160, 300, 175, 30),   # Left platform
    Platform(665, 300, 175, 30),   # Right platform
    Platform(412, 190, 175, 30)    # Top middle platform
]

# Draw every platform
def draw_platforms(screen):

    for platform in platforms:
        platform.draw(screen)

