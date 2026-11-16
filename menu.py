#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/15/26
#Description: Menu screens for the platformer game, character select, win and lose screens

import pygame

# Sets up Menu class, draws every non-gameplay screen
class Menu:
    def __init__(self, width, height):

        self.width = width
        self.height = height

        # Fonts (pygame must already be initialized)
        self.title_font = pygame.font.SysFont("arial", 72, bold=True)
        self.big_font = pygame.font.SysFont("arial", 40, bold=True)
        self.font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

    # Draw centered text
    def draw_text(self, screen, text, font, color, center):

        image = font.render(text, True, color)
        screen.blit(image, image.get_rect(center=center))

    # Character select screen (start screen)
    # characters is the list loaded from the CSV, step is 0 for player 1 and 1 for player 2
    def draw_character_select(self, screen, characters, step, input_text, p1_choice,
                              p1_color, p2_color, error):

        screen.fill((20, 25, 50))
        center_x = self.width // 2

        self.draw_text(screen, "CHARACTER SELECT", self.title_font, (255, 255, 255), (center_x, 70))

        # Whose turn it is
        if step == 0:
            turn_name, turn_color = "PLAYER 1", p1_color
        else:
            turn_name, turn_color = "PLAYER 2", p2_color
        self.draw_text(screen, turn_name + ", pick your character", self.big_font, turn_color, (center_x, 140))

        # Plain list of the characters in the middle of the screen
        self.draw_text(screen, "1: Knight (sword), 2: Brawler (fists), 3: Tank (claymore),", self.font,
                       (255, 255, 255), (center_x, self.height // 2 - 20))
        self.draw_text(screen, "4: Ninja (dagger), 5: Sniper (staff)", self.font,
                       (255, 255, 255), (center_x, self.height // 2 + 20))

        # Input box for typing the id
        self.draw_text(screen, "Enter NUMBER, then press ENTER", self.font, (220, 220, 220), (center_x, 440))

        box = pygame.Rect(0, 0, 140, 60)
        box.center = (center_x, 500)
        pygame.draw.rect(screen, (40, 50, 80), box)

        self.draw_text(screen, input_text, self.big_font, (255, 255, 255), box.center)

        # Error message for an invalid id
        if error:
            self.draw_text(screen, error, self.small_font, (255, 120, 120), (center_x, 550))

    # Win and lose screen, drawn on top of the last frame of the game
    # winner and loser are Player objects (both None means a tie)
    def draw_game_over_screen(self, screen, winner, loser):

        # Dim the game behind the text
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))

        center_x = self.width // 2

        if winner is None:
            self.draw_text(screen, "IT'S A TIE!", self.title_font, (255, 255, 255), (center_x, 200))
            self.draw_text(screen, "Both players fell off at the same time", self.font, (220, 220, 220), (center_x, 280))
        else:
            self.draw_text(screen, winner.name.upper() + " WINS!", self.title_font, winner.color, (center_x, 200))
            self.draw_text(screen, loser.name + " loses - fell off the platform", self.font, (220, 220, 220),
                           (center_x, 280))

        self.draw_text(screen, "Press R to Rematch", self.big_font, (255, 215, 0), (center_x, 400))
        self.draw_text(screen, "Press ESC for Character Select", self.font, (255, 255, 255), (center_x, 460))
