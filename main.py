#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/14/26
#Description: Main file for King of Platforms. Creates game window with both players, and runs game loop.

import pygame
from player import Player
from game_platform import draw_platforms


def main():

    # Initialize pygame
    pygame.init()

    # Create game window
    screen = pygame.display.set_mode((1000, 600))    # Set game window 1000x600
    pygame.display.set_caption("King of Platforms")

    # Create clock
    clock = pygame.time.Clock()    # Controls game speed

    # Create player 1 (x, y, color, controls)
    player1 = Player(300, 350, (150, 0, 0), {
        "left": pygame.K_a,    # A moves left
        "right": pygame.K_d    # D moves right
    })

    # Create player 2 (x, y, color, controls)
    player2 = Player(600, 350, (0, 0, 255), {
        "left": pygame.K_LEFT,    # Left arrow moves left
        "right": pygame.K_RIGHT    # Right arrow moves right
    })

    # Main loop for game (keeps looping when true)
    running = True

    while running:

        # Allow user to quit
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Color background with light blue
        screen.fill((135, 206, 235))

        # Draw platforms from game_platform file
        draw_platforms(screen)

        # Move players
        player1.move()
        player2.move()

        # Draw players
        player1.draw(screen)
        player2.draw(screen)

        # Update display
        pygame.display.flip()

        # Limit game to 60 FPS
        clock.tick(60)

    # Close pygame if quit
    pygame.quit()


if __name__ == "__main__":
    main()
