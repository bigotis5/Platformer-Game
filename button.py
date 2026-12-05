#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 12/5/26
#Description: Button class for clickable buttons.

import pygame

# Sets up Button class, a box with text that can be clicked
class Button:

    # Store the button's position, size, and text
    def __init__(self, x, y, width, height, text):

        self.rect = pygame.Rect(x, y, width, height)
        self.text = text

    # Draw the box with the text in the middle
    def draw(self, screen, font):

        pygame.draw.rect(screen, (45, 55, 90), self.rect)
        image = font.render(self.text, True, (255, 255, 255))
        screen.blit(image, image.get_rect(center=self.rect.center))

    # True if the mouse clicked inside the button
    def is_clicked(self, mouse_pos):

        return self.rect.collidepoint(mouse_pos)
