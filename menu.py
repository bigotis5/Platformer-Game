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

        # Menu background colors and simple language options
        self.menu_bg_colors = [
            ("Blue", (20, 25, 50)),
            ("Green", (18, 42, 32)),
            ("Purple", (42, 20, 48)),
            ("Gray", (30, 30, 34)),
        ]
        self.bg_index = 0
        self.language = "EN"

        self.texts = {
            "EN": {
                "title": "CHARACTER SELECT",
                "pick": ", pick your character",
                "enter": "Enter NUMBER, then press ENTER",
                "map": "Map",
                "settings": "Press TAB for Map & Settings",
                "rematch": "Press R to Rematch",
                "esc": "Press ESC for Character Select",
            },
            "ES": {
                "title": "SELECCION DE PERSONAJE",
                "pick": ", elige tu personaje",
                "enter": "Escribe un NUMERO y presiona ENTER",
                "map": "Mapa",
                "settings": "Presiona TAB para Mapa y Ajustes",
                "rematch": "Presiona R para Revancha",
                "esc": "Presiona ESC para Seleccion",
            },
        }

    # Helpers for menu color and language
    def get_bg_color(self):
        return self.menu_bg_colors[self.bg_index][1]

    def cycle_bg_color(self):
        self.bg_index = (self.bg_index + 1) % len(self.menu_bg_colors)

    def toggle_language(self):
        self.language = "ES" if self.language == "EN" else "EN"

    def t(self, key):
        return self.texts[self.language][key]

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
                              p1_color, p2_color, error, map_name="Classic"):  # >>> ADDED: map_name

        screen.fill(self.get_bg_color())  # >>> ADDED: uses customizer background color
        center_x = self.width // 2

        self.draw_text(screen, self.t("title"), self.title_font, (255, 255, 255), (center_x, 60))  # >>> ADDED

        # Whose turn it is
        if step == 0:
            turn_name, turn_color = "PLAYER 1", p1_color
        else:
            turn_name, turn_color = "PLAYER 2", p2_color
        self.draw_text(screen, turn_name + self.t("pick"), self.big_font, turn_color, (center_x, 120))  # >>> ADDED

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
        self.draw_text(screen, self.t("enter"), self.font, (220, 220, 220), (center_x, 340))  # >>> ADDED

        box = pygame.Rect(0, 0, 140, 50)
        box.center = (center_x, 382)
        pygame.draw.rect(screen, (40, 50, 80), box)

        self.draw_text(screen, input_text, self.big_font, (255, 255, 255), box.center)

        # Error message for an invalid id
        if error:
            self.draw_text(screen, error, self.small_font, (255, 120, 120), (center_x, 420))

        # Displays summary of controls for player
        self.draw_text(screen, "P1: A/D Move | W Jump | S Drop | F Attack", self.small_font,
                       p1_color, (center_x, 468))  # >>> ADDED: slight y adjust for space
        self.draw_text(screen, "P2: Arrows Move/Jump/Drop | R-Shift Attack", self.small_font,
                       p2_color, (center_x, 498))  # >>> ADDED: slight y adjust for space

        # Show selected map and settings shortcut
        self.draw_text(screen, f"{self.t('map')}: {map_name}  |  {self.t('settings')}", self.small_font,
                       (220, 220, 220), (center_x, 540))

    # Settings & Map overlay drawn when TAB is pressed on select screen
    def draw_settings_overlay(self, screen, map_name):
        box = pygame.Rect(180, 110, self.width - 360, self.height - 220)
        pygame.draw.rect(screen, (15, 18, 30), box, border_radius=12)
        pygame.draw.rect(screen, (180, 190, 220), box, width=2, border_radius=12)

        cx = box.centerx
        bg_label = self.menu_bg_colors[self.bg_index][0]
        lang_label = "English" if self.language == "EN" else "Espanol"

        self.draw_text(screen, "MAP & SETTINGS", self.big_font, (255, 255, 255), (cx, box.top + 45))
        self.draw_text(screen, f"[1] {self.t('map')}: {map_name}", self.font, (255, 220, 120), (cx, box.top + 115))
        self.draw_text(screen, f"[2] Menu Color: {bg_label}", self.font, (160, 230, 255), (cx, box.top + 165))
        self.draw_text(screen, f"[3] Language: {lang_label}", self.font, (180, 255, 180), (cx, box.top + 215))
        self.draw_text(screen, "Press TAB again to close", self.small_font, (210, 210, 210), (cx, box.bottom - 35))

    # Match clock in the top right corner (turns red in the last 10 seconds)
    def draw_timer(self, screen, time_left_ms):

        seconds = max(0, (time_left_ms + 999) // 1000)
        color = (200, 0, 0) if seconds <= 10 else (255, 255, 255)

        box = pygame.Rect(self.width - 110, 10, 100, 44)
        pygame.draw.rect(screen, (15, 18, 30), box, border_radius=8)
        pygame.draw.rect(screen, (180, 190, 220), box, width=2, border_radius=8)
        self.draw_text(screen, str(seconds // 60) + ":" + str(seconds % 60).zfill(2),
                       self.big_font, color, box.center)

    # Pause menu, drawn on top of the frozen match
    def draw_pause_menu(self, screen):

        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))

        center_x = self.width // 2
        self.draw_text(screen, "PAUSED", self.title_font, (255, 255, 255), (center_x, 200))
        self.draw_text(screen, "Press ESC to Resume", self.big_font, (255, 215, 0), (center_x, 300))
        self.draw_text(screen, "Press Q to Quit to Character Select", self.font, (255, 255, 255), (center_x, 360))

    # Win and lose screen, drawn on top of the last frame of the game
    # winner and loser are Player objects (both None means a tie)
    def draw_game_over_screen(self, screen, winner, loser, timed_out=False):

        # Dim the game behind the text
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))

        center_x = self.width // 2

        if winner is None:
            self.draw_text(screen, "IT'S A TIE!", self.title_font, (255, 255, 255), (center_x, 200))
            if timed_out:
                self.draw_text(screen, "Time's up - nobody won in time", self.font, (220, 220, 220), (center_x, 280))
            else:
                self.draw_text(screen, "Both players fell off at the same time", self.font, (220, 220, 220), (center_x, 280))
        else:
            self.draw_text(screen, winner.name.upper() + " WINS!", self.title_font, winner.color, (center_x, 200))
            self.draw_text(screen, loser.name + " loses - fell off the platform", self.font, (220, 220, 220),
                           (center_x, 280))

        self.draw_text(screen, self.t("rematch"), self.big_font, (255, 215, 0), (center_x, 360))  # >>> ADDED
        self.draw_text(screen, self.t("esc"), self.font, (255, 255, 255), (center_x, 400))  # >>> ADDED
