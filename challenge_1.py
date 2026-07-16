# Challenge 1: Starfield Simulation
# View the Challenge Here: https://thecodingtrain.com/challenges/1-starfield
import pygame
import math
from random import randint
from sys import exit

pygame.init()

MAIN_SCREEN = pygame.display.set_mode(size=(600, 600))
CLOCK = pygame.time.Clock()
CIRCLES = pygame.sprite.Group()
circle_tick = 0

class Circle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image: pygame.Surface = pygame.Surface((20, 20), pygame.SRCALPHA).convert_alpha()

        self.radius = 1
        self.speed = 0
        self.angle_radians = math.radians(randint(0, 360))
        self.x = 300 + randint(0, 20) * math.cos(self.angle_radians)
        self.y = 300 + randint(0, 20) * math.sin(self.angle_radians)
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def update(self) -> None:
        pygame.draw.circle(self.image, pygame.Color('#ffffff'), (10, 10), self.radius)
        self.radius += 0.1
        self.speed += 1
        self.rect.x += (3 + self.speed) * math.cos(self.angle_radians)
        self.rect.y += (3 + self.speed) * math.sin(self.angle_radians)
        self.kill_circle()
    
    def kill_circle(self):
        if self.rect.x > 600 or self.rect.y > 600:
            self.kill()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    MAIN_SCREEN.fill(pygame.Color("#000000"))

    if circle_tick % 3 == 0:
        CIRCLES.add(Circle())
    circle_tick = (circle_tick + 1) % 3

    CIRCLES.draw(MAIN_SCREEN)
    CIRCLES.update()

    pygame.display.update()
    CLOCK.tick(60)