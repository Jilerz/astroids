import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius
    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
        )    
    def update(self, dt):
        self.position += (self.velocity * dt)
    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            roid1_velocity = pygame.Vector2.rotate(self.velocity, angle)
            roid2_velocity = pygame.Vector2.rotate(self.velocity, -angle)
            self.radius = ASTEROID_MIN_RADIUS
            roid1 = Asteroid(self.position.x, self.position.y, self.radius)
            roid2 = Asteroid(self.position.x, self.position.y, self.radius)
            roid1.velocity = roid1_velocity * 1.2
            roid2.velocity = roid2_velocity * 1.2



        