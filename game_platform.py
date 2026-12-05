#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/14/26
#Description: Player class for movement, jumping, gravity, dropping through platforms, and attacking.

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

# Different map layouts players can pick from
MAPS = {
    "Map #1": platforms,
    "Map #2": [
        Platform(100, 460, 800, 30, one_way=False),
        Platform(140, 330, 140, 25, one_way=True),
        Platform(720, 330, 140, 25, one_way=True),
        Platform(290, 220, 150, 25, one_way=True),
        Platform(560, 220, 150, 25, one_way=True),
    ],
    "Map #3": [
        Platform(180, 450, 640, 30, one_way=False),
        Platform(380, 310, 240, 25, one_way=True),
        Platform(200, 200, 150, 25, one_way=True),
        Platform(650, 200, 150, 25, one_way=True),
    ],
}

MAP_NAMES = list(MAPS.keys())

def get_map_platforms(map_name):
    return MAPS.get(map_name, platforms)

# Draw every platform
def draw_platforms(screen, platform_list=None):  # >>> ADDED: optional platform_list parameter
    target_platforms = platform_list if platform_list is not None else platforms  # >>> ADDED
    for platform in target_platforms:  # >>> ADDED
        platform.draw(screen)
