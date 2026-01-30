import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player



def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Instantiate player in the middle of the screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)


    # New: FPS control
    clock = pygame.time.Clock()
    dt = 0

    # Game loop
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        player.draw(screen)

        pygame.display.flip()

        # Limit to 60 FPS and get delta time
        dt = clock.tick(60) / 1000
        # print(dt)  # <-- remove this line eventually


if __name__ == "__main__":
    main()

