import pygame
import random
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circle_shape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        """Split asteroid into smaller asteroids if possible"""
        # Kill this asteroid first
        self.kill()

        # If already small, stop
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Log split event
        log_event("asteroid_split")

        # Random rotation angle between 20 and 50 degrees
        angle = random.uniform(20, 50)

        # Rotate velocity for the two new asteroids
        vel1 = self.velocity.rotate(angle) * 1.2
        vel2 = self.velocity.rotate(-angle) * 1.2

        # New radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Create two new asteroids at the same position
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = vel1

        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = vel2
