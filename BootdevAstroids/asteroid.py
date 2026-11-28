from logger import log_event
import pygame, constants,random
from pygame.math import Vector2

from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white", self.position,self.radius,constants.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20,50)
        new_rot_right = self.velocity.rotate(new_angle)
        new_rot_left = self.velocity.rotate(-new_angle)
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        split_asteroid_01 = Asteroid(self.position.x,self.position.y,new_radius)
        split_asteroid_02 = Asteroid(self.position.x,self.position.y,new_radius)
        split_asteroid_01.velocity = new_rot_right*1.2
        split_asteroid_02.velocity = new_rot_left*1.2
