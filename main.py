#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/14/26
#Description: Make a platformer game in python for  a school project.

import pygame
from player import Player
from game_platform import draw_platforms


def main():

    # Initialize pygame
    pygame.init()

    # Create game window
    screen = pygame.display.set_mode((1000, 600))
    pygame.display.set_caption("Platform Fighter")

    # Create clock
    clock = pygame.time.Clock()

    # Create player 1 (color, height, width & position)
    player1 = Player(300, 350, (150, 0, 0), {
        "left": pygame.K_a,
        "right": pygame.K_d
    })

    # Create player 2 (color, height, width & position)
    player2 = Player(600, 350, (0, 0, 255), {
        "left": pygame.K_LEFT,
        "right": pygame.K_RIGHT
    })

    # Main loop for game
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
