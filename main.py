#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
# Date: 11/15/26
#Description: Make a platformer game in python for  a school project.

import os
import pygame
from player import Player, load_characters
from game_platform import platforms, draw_platforms, MAP_NAMES, get_map_platforms  # >>> ADDED: MAP_NAMES, get_map_platforms
from combat import handle_combat
from menu import Menu
from stats import Stats

WIDTH = 1000
HEIGHT = 600

# Character data file (keep it in the same folder as this file)
CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "platformer_data.csv")

# Game states
SELECT = "select"
PLAYING = "playing"
GAME_OVER = "game_over"


# Find a character by the id the player typed
def find_character(characters, text):

    if text.isdigit():
        for character in characters:
            if character["id"] == int(text):
                return character
    return None


def main():

    # Initialize pygame
    pygame.init()

    # Create game window
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Platform Fighter")

    # Create clock
    clock = pygame.time.Clock()

    # Create menu screens and load the characters
    characters = load_characters(CSV_PATH)
    menu = Menu(WIDTH, HEIGHT, characters)

    # Match history
    stats = Stats()

    ids = [character["id"] for character in characters]
    invalid_message = "Please enter a valid ID: 1, 2, 3"

    # Create player 1 (x, platform top, color, controls, name)
    player1 = Player(220, 300, (150, 0, 0), {
        "left": pygame.K_a,
        "right": pygame.K_d,
        "jump": pygame.K_w,
        "down": pygame.K_s,
        "attack": pygame.K_f
    }, "Player 1")

    # Create player 2 (x, platform top, color, controls, name)
    player2 = Player(740, 300, (0, 0, 255), {
        "left": pygame.K_LEFT,
        "right": pygame.K_RIGHT,
        "jump": pygame.K_UP,
        "down": pygame.K_DOWN,
        "attack": pygame.K_RSHIFT
    }, "Player 2")

    state = SELECT
    select_step = 0   # 0 = player 1 is picking, 1 = player 2 is picking
    input_text = ""
    error = ""
    p1_choice = None
    winner = None
    loser = None
    current_map_index = 0   # >>> ADDED: tracks selected map
    show_settings = False   # >>> ADDED: toggles settings overlay

    # Main loop for game
    running = True

    while running:

        # Allow user to quit and use menu keys
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                # Character select: type an id, press enter to confirm
                if state == SELECT:
                    if event.key == pygame.K_TAB:  # >>> ADDED: toggle settings/map overlay
                        show_settings = not show_settings
                    elif show_settings:  # >>> ADDED: handle keys inside settings overlay
                        if event.key == pygame.K_1:
                            current_map_index = (current_map_index + 1) % len(MAP_NAMES)
                        elif event.key == pygame.K_2:
                            menu.cycle_bg_color()
                        elif event.key == pygame.K_3:
                            menu.toggle_language()
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        choice = find_character(characters, input_text)

                        if choice is None:
                            error = invalid_message
                        elif select_step == 0:
                            p1_choice = choice
                            select_step = 1
                            input_text = ""
                            error = ""
                        else:
                            player1.set_character(p1_choice)
                            player2.set_character(choice)
                            state = PLAYING

                    elif event.key == pygame.K_BACKSPACE:
                        input_text = input_text[:-1]
                        error = ""

                    elif event.unicode in "0123456789" and event.unicode != "" and len(input_text) < 2:
                        input_text += event.unicode
                        error = ""

                # Rematch or go back to character select from the game over screen
                elif state == GAME_OVER:
                    if event.key == pygame.K_r:
                        player1.reset()
                        player2.reset()
                        state = PLAYING
                    elif event.key == pygame.K_ESCAPE:
                        select_step = 0
                        input_text = ""
                        error = ""
                        p1_choice = None
                        show_settings = False  # >>> ADDED
                        state = SELECT

        active_map_name = MAP_NAMES[current_map_index]  # >>> ADDED
        active_platforms = get_map_platforms(active_map_name)  # >>> ADDED

        if state == SELECT:
            menu.draw_character_select(screen, characters, select_step, input_text, p1_choice,
                                       player1.color, player2.color, error, active_map_name)  # >>> ADDED: active_map_name
            if show_settings:  # >>> ADDED
                menu.draw_settings_overlay(screen, active_map_name)

        else:
            if state == PLAYING:
                # Move players
                player1.move(active_platforms)  # >>> ADDED: use active_platforms
                player2.move(active_platforms)  # >>> ADDED: use active_platforms

                # Check weapon hits
                handle_combat(player1, player2)
                handle_combat(player2, player1)

                # Whoever falls off first loses
                p1_out = player1.is_out(WIDTH, HEIGHT)
                p2_out = player2.is_out(WIDTH, HEIGHT)

                if p1_out or p2_out:
                    if p1_out and p2_out:
                        winner, loser = None, None
                    elif p1_out:
                        winner, loser = player2, player1
                    else:
                        winner, loser = player1, player2
                    state = GAME_OVER

                    # Save the result to the match history
                    if winner is not None:
                        stats.add_match(winner.character["character"], loser.character["character"])

            # Color background with light blue
            screen.fill((135, 206, 235))

            # Draw platforms from game_platform file
            draw_platforms(screen, active_platforms)  # >>> ADDED: use active_platforms

            # Draw players
            player1.draw(screen)
            player2.draw(screen)

            # Win and lose screen on top of the last frame
            if state == GAME_OVER:
                menu.draw_game_over_screen(screen, winner, loser)

                # Show the winner's stats under the win screen
                if winner is not None:
                    name = winner.character["character"]
                    wins = stats.wins(name)
                    rate = round(stats.win_rate(name))
                    stats_text = name.capitalize() + ": " + str(wins) + " wins, " + str(rate) + "% win rate"
                    menu.draw_text(screen, stats_text, menu.font, (255, 255, 255), (WIDTH // 2, 525))
                    menu.draw_text(screen, "Most wins overall: " + stats.top_character().capitalize(),
                                   menu.small_font, (220, 220, 220), (WIDTH // 2, 565))

        # Update display
        pygame.display.flip()

        # Limit game to 60 FPS
        clock.tick(60)

    # Close pygame if quit
    pygame.quit()

if __name__ == "__main__":
    main()
