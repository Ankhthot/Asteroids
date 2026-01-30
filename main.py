import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys



def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Add Player class to these groups
    Player.containers = (updatable, drawable)

    # Asteroids group
    asteroids = pygame.sprite.Group()

    # Add Asteroid class to groups
    Asteroid.containers = (asteroids, updatable, drawable)

    # Shots group
    shots = pygame.sprite.Group()

    # Add Shot class to groups
    from shot import Shot
    Shot.containers = (shots, updatable, drawable)


    # Instantiate player in the middle of the screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Asteroid spawner
    AsteroidField.containers = (updatable,)  # Only needs to be updatable
    asteroid_field = AsteroidField()

    # FPS control
    clock = pygame.time.Clock()
    dt = 0

    # Game loop
    while True:
        log_state()

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Update all objects
        updatable.update(dt)

        # Check collisions between shots and asteroids
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.kill()  # remove asteroid from all groups
                    shot.kill()      # remove shot from all groups


        # Check collisions between player and asteroids
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # Clear screen
        screen.fill("black")

        # Draw all drawable objects
        for obj in drawable:
            obj.draw(screen)

        # Flip display
        pygame.display.flip()

        # Limit to 60 FPS and get delta time
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()


