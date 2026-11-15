#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/14/26
#Description: Player class for moving and drawing each player.

import pygame

# Define Player class, set up characteristics for both players
class Player:
    def __init__(self, x, y, color, controls):

        self.x = x    # Horizontal position
        self.y = y    # Vertical position
        self.color = color    # Player color
        self.speed = 5    # Player speed
        self.controls = controls    # Player controls
        self.width = 40    # Player width
        self.height = 100    # Player height

    # Define player movement left and right
    def move(self):

        keys = pygame.key.get_pressed()

        # Move left and right
        if keys[self.controls["right"]]:
            self.x += self.speed
        if keys[self.controls["left"]]:
            self.x -= self.speed

    # Initially draw, and continually redraw players when players move
    def draw(self, screen):

        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
