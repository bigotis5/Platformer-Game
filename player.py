#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/14/26
#Description: Make a platformer game in python for  a school project.

import pygame

# Define Player class, set up characteristics for both players
class Player:
    def __init__(self, x, y, color, controls):

        self.x = x
        self.y = y
        self.color = color
        self.speed = 5
        self.controls = controls
        self.width = 40
        self.height = 100

    # Define movement class left and right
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
