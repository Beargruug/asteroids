import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            'white',
            self.position,
            self.radius,
            LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event('asteroid_split')
        rotation = random.uniform(20, 50)
        vector1 = self.velocity.rotate(rotation)
        vector2 = self.velocity.rotate(rotation * -1)
        self.radius -= ASTEROID_MIN_RADIUS

        one = Asteroid(self.position.x, self.position.y, self.radius)
        two = Asteroid(self.position.x, self.position.y, self.radius)

        one.velocity = vector1 * 1.2
        two.velocity = vector2 * 1.2
