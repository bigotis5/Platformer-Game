#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/15/26
#Description: Main file for King of Platforms. Runs character select, settings, the fight, and the game over screen.

import os
import pygame
from player import Player, load_characters
from game_platform import platforms, draw_platforms, MAP_NAMES, get_map_platforms
from combat import handle_combat
from menu import Menu
from stats import Stats
from button import Button

# Size of the game window in pixels
WIDTH = 1000
HEIGHT = 600

# Character data file (keep it in the same folder as this file)
CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "platformer_data.csv")

# Game states (which screen the game is on)
SELECT = "select"
PLAYING = "playing"
GAME_OVER = "game_over"
HISTORY = "history"

# Length of one match in seconds
MATCH_SECONDS = 60


# Find a character by the id the player typed
def find_character(characters, text):

    # Only check if the player typed a number
    if text.isdigit():
        # Look through every character for a matching id
        for character in characters:
            if character["id"] == int(text):
                return character

    # No matching character
    return None


# Runs the whole game
def main():

    # Initialize pygame
    pygame.init()

    # Create game window
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Platform Fighter")

    # Create clock to control game speed
    clock = pygame.time.Clock()

    # Load the characters from the CSV and create the menu screens
    characters = load_characters(CSV_PATH)
    menu = Menu(WIDTH, HEIGHT, characters)

    # Match history
    stats = Stats()

    # Buttons to open and close the match history screen
    history_button = Button(820, 555, 160, 35, "Match History")
    back_button = Button(20, 545, 120, 40, "Back")

    # List of every valid character id
    ids = [character["id"] for character in characters]

    # Message shown when an invalid id is typed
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

    # Start on the character select screen
    state = SELECT

    # 0 = player 1 is picking, 1 = player 2 is picking
    select_step = 0

    # Number the player is typing
    input_text = ""

    # Error message to show (empty means no error)
    error = ""

    # Character player 1 picked
    p1_choice = None

    # Winner and loser of the last match
    winner = None
    loser = None

    # Which map is selected
    current_map_index = 0

    # True when the settings menu is open
    show_settings = False

    # Time left in the match (milliseconds) and whether the match is paused
    time_left_ms = MATCH_SECONDS * 1000
    paused = False

    # True if the last match ended because the clock ran out
    timed_out = False

    # Milliseconds the last frame took (used to count the clock down)
    frame_ms = 0

    # Main loop for game (keeps looping while True)
    running = True

    while running:

        # Allow user to quit and use menu keys
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Mouse clicks on the history buttons
            if event.type == pygame.MOUSEBUTTONDOWN:
                if state == SELECT and history_button.is_clicked(event.pos):
                    state = HISTORY
                elif state == HISTORY and back_button.is_clicked(event.pos):
                    state = SELECT

            # A key was pressed
            if event.type == pygame.KEYDOWN:

                # Character select: type an id, press enter to confirm
                if state == SELECT:

                    # Tab opens or closes the settings menu
                    if event.key == pygame.K_TAB:
                        show_settings = not show_settings

                    # Keys inside the settings menu
                    elif show_settings:
                        # 1 changes the map
                        if event.key == pygame.K_1:
                            current_map_index = (current_map_index + 1) % len(MAP_NAMES)
                        # 2 changes the menu background color
                        elif event.key == pygame.K_2:
                            menu.cycle_bg_color()
                        # 3 switches between English and Spanish
                        elif event.key == pygame.K_3:
                            menu.toggle_language()

                    # Enter confirms the typed id
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        choice = find_character(characters, input_text)

                        # Typed id doesn't exist, show the error
                        if choice is None:
                            error = invalid_message

                        # Player 1 picked, now it's player 2's turn
                        elif select_step == 0:
                            p1_choice = choice
                            select_step = 1
                            input_text = ""
                            error = ""

                        # Player 2 picked, give both players their characters and start
                        else:
                            player1.set_character(p1_choice)
                            player2.set_character(choice)
                            time_left_ms = MATCH_SECONDS * 1000
                            paused = False
                            timed_out = False
                            state = PLAYING

                    # Backspace deletes the last digit typed
                    elif event.key == pygame.K_BACKSPACE:
                        input_text = input_text[:-1]
                        error = ""

                    # Add a typed digit (up to 2 digits)
                    elif event.unicode in "0123456789" and event.unicode != "" and len(input_text) < 2:
                        input_text += event.unicode
                        error = ""

                # Esc pauses or resumes the match
                elif state == PLAYING:
                    if event.key == pygame.K_ESCAPE:
                        paused = not paused

                    # Q quits the paused match back to character select
                    elif paused and event.key == pygame.K_q:
                        player1.reset()
                        player2.reset()
                        paused = False
                        select_step = 0
                        input_text = ""
                        error = ""
                        p1_choice = None
                        show_settings = False
                        state = SELECT

                # Rematch or go back to character select from the game over screen
                elif state == GAME_OVER:

                    # R restarts the match with the same characters
                    if event.key == pygame.K_r:
                        player1.reset()
                        player2.reset()
                        time_left_ms = MATCH_SECONDS * 1000
                        timed_out = False
                        state = PLAYING

                    # Esc goes back to character select
                    elif event.key == pygame.K_ESCAPE:
                        select_step = 0
                        input_text = ""
                        error = ""
                        p1_choice = None
                        show_settings = False
                        state = SELECT

        # Get the name and platforms of the selected map
        active_map_name = MAP_NAMES[current_map_index]
        active_platforms = get_map_platforms(active_map_name)

        # Draw the character select screen
        if state == SELECT:
            menu.draw_character_select(screen, characters, select_step, input_text, p1_choice,
                                       player1.color, player2.color, error, active_map_name)

            # Draw the Match History button
            history_button.draw(screen, menu.small_font)

            # Draw the settings menu on top if it's open
            if show_settings:
                menu.draw_settings_overlay(screen, active_map_name)

        # Match history screen
        elif state == HISTORY:
            screen.fill((20, 25, 50))
            menu.draw_text(screen, "MATCH HISTORY", menu.big_font, (255, 255, 255), (WIDTH // 2, 50))

            # Last 10 matches, newest first
            recent = stats.history.iloc[::-1].head(10)
            y = 110
            for match_winner, match_loser in zip(recent["winner"], recent["loser"]):
                menu.draw_text(screen, match_winner.capitalize() + " beat " + match_loser.capitalize(),
                               menu.font, (230, 230, 230), (WIDTH // 2, y))
                y += 40

            back_button.draw(screen, menu.small_font)

        # Fighting or game over
        else:
            if state == PLAYING and not paused:
                # Count the clock down
                time_left_ms -= frame_ms

                # Move players
                player1.move(active_platforms)
                player2.move(active_platforms)

                # Check weapon hits (each player attacking the other)
                handle_combat(player1, player2)
                handle_combat(player2, player1)

                # Whoever falls off first loses
                p1_out = player1.is_out(WIDTH, HEIGHT)
                p2_out = player2.is_out(WIDTH, HEIGHT)

                # Decide the winner (both falling at once is a tie)
                if p1_out or p2_out:
                    if p1_out and p2_out:
                        winner, loser = None, None
                    elif p1_out:
                        winner, loser = player2, player1
                    else:
                        winner, loser = player1, player2
                    timed_out = False
                    state = GAME_OVER

                    # Save the result to the match history, characters and players
                    if winner is not None:
                        stats.add_match(
                            winner.character["character"],
                            loser.character["character"],
                            winner.name,
                            loser.name
                        )

                # Time ran out and nobody has won, so the match is a tie
                elif time_left_ms <= 0:
                    time_left_ms = 0
                    winner, loser = None, None
                    timed_out = True
                    state = GAME_OVER

            # Color background with light blue
            screen.fill((135, 206, 235))

            # Draw the platforms of the selected map
            draw_platforms(screen, active_platforms)

            # Draw players
            player1.draw(screen)
            player2.draw(screen)

            # Match clock in the top right corner
            if state in (PLAYING, GAME_OVER):
                menu.draw_timer(screen, time_left_ms)

            # Pause menu on top of the frozen match
            if state == PLAYING and paused:
                menu.draw_pause_menu(screen)

            # Win and lose screen on top of the last frame
            if state == GAME_OVER:
                menu.draw_game_over_screen(screen, winner, loser, timed_out)

                # Show the winner's stats under the win screen
                if winner is not None:
                    name = winner.character["character"]
                    wins = stats.wins(name)
                    rate = round(stats.win_rate(name))
                    stats_text = name.capitalize() + ": " + str(wins) + " wins, " + str(rate) + "% win rate"
                    menu.draw_text(screen, stats_text, menu.font, (255, 255, 255), (WIDTH // 2, 475))
                    menu.draw_text(screen, "Most wins overall: " + stats.top_character().capitalize(),
                                   menu.small_font, (220, 220, 220), (WIDTH // 2, 565))
                # Call for Player 1's win percentage
                p1_wins = stats.player_wins("Player 1")
                p1_rate = round(stats.player_win_rate("Player 1"))

                menu.draw_text(screen, "Player 1: " + str(p1_wins) + " wins, " +
                               str(p1_rate) + "% win rate",
                               menu.small_font, (255, 255, 255), (WIDTH // 2, 510))

                # Call for Player 2's win percentage
                p2_wins = stats.player_wins("Player 2")
                p2_rate = round(stats.player_win_rate("Player 2"))

                menu.draw_text(screen, "Player 2: " + str(p2_wins) + " wins, " +
                               str(p2_rate) + "% win rate",
                               menu.small_font, (255, 255, 255), (WIDTH // 2, 535))

                # Display which player has won the most in a session
                top_player = stats.top_player()

                if top_player is not None:
                    menu.draw_text(screen, "Most winning player: " + top_player,
                                   menu.small_font, (220, 220, 220), (WIDTH // 2, 590))

        # Update display
        pygame.display.flip()

        # Limit game to 60 FPS
        frame_ms = clock.tick(60)

    # Close pygame if quit
    pygame.quit()


# Only start the game when this file is run directly
if __name__ == "__main__":
    main()
