#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/15/26
#Description: Menu screens for the platformer game, character select, win and lose screens

import os
import pygame

# Sets up Menu class, draws every non-gameplay screen
class Menu:
    def __init__(self, width, height, characters=None):

        self.width = width
        self.height = height

        # Fonts (pygame must already be initialized)
        self.title_font = pygame.font.SysFont("arial", 72, bold=True)
        self.big_font = pygame.font.SysFont("arial", 40, bold=True)
        self.font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)
        
        self.portraits = {}
            if characters:
                self.load_portraits(characters)

    # Load fighter pictures into the menu from the images file
    def load_portraits(self, characters):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        for char in characters:
            name = char["character"]
            if name == "default":
                continue
            img_path = os.path.join(base_dir, "images", f"{name}.png")
            if os.path.exists(img_path):
                img = pygame.image.load(img_path).convert_alpha()
                self.portraits[char["id"]] = pygame.transform.scale(img, (65, 85))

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

        self.draw_text(screen, "CHARACTER SELECT", self.title_font, (255, 255, 255), (center_x, 60))

        # Whose turn it is
        if step == 0:
            turn_name, turn_color = "PLAYER 1", p1_color
        else:
            turn_name, turn_color = "PLAYER 2", p2_color
        self.draw_text(screen, turn_name + ", pick your character", self.big_font, turn_color, (center_x, 120))

        # Fighter portraits for selection display
        selectable = [c for c in characters if c["character"] != "default"]
        if selectable:
            card_w, card_h, gap = 150, 155, 16
            total_w = len(selectable) * card_w + (len(selectable) - 1) * gap
            start_x = (self.width - total_w) // 2
            typed_id = int(input_text) if input_text.isdigit() else None

            for i, char in enumerate(selectable):
                card = pygame.Rect(start_x + i * (card_w + gap), 150, card_w, card_h)
                is_selected = typed_id == char["id"] or (p1_choice and p1_choice["id"] == char["id"])
                pygame.draw.rect(screen, (35, 45, 80), card, border_radius=8)
                pygame.draw.rect(screen, turn_color if is_selected else (90, 105, 150), card,
                                 width=3 if is_selected else 1, border_radius=8)

                self.draw_text(screen, f"{char['id']}: {char['character'].title()}", self.small_font,
                               (255, 255, 255), (card.centerx, card.top + 16))

                portrait = self.portraits.get(char["id"])
                if portrait:
                    screen.blit(portrait, portrait.get_rect(center=(card.centerx, card.top + 72)))

                self.draw_text(screen, char["weapon_name"], self.small_font,
                               (210, 220, 245), (card.centerx, card.bottom - 18))

        # Input box for typing the id
        self.draw_text(screen, "Enter NUMBER, then press ENTER", self.font, (220, 220, 220), (center_x, 340))

        box = pygame.Rect(0, 0, 140, 50)
        box.center = (center_x, 382)
        pygame.draw.rect(screen, (40, 50, 80), box)

        self.draw_text(screen, input_text, self.big_font, (255, 255, 255), box.center)

        # Error message for an invalid id
        if error:
            self.draw_text(screen, error, self.small_font, (255, 120, 120), (center_x, 420))

        # Displays summary of controls for player
        self.draw_text(screen, "P1: A/D Move | W Jump | S Drop | F Attack", self.small_font,
                       p1_color, (center_x, 475))
        self.draw_text(screen, "P2: Arrows Move/Jump/Drop | R-Shift Attack", self.small_font,
                       p2_color, (center_x, 510))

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
