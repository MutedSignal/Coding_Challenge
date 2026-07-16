# Challenge 4: Purple Rain
# View the Challenge Here: https://thecodingtrain.com/challenges/4-purple-rain

import pygame
from random import randint
from sys import exit

pygame.init()

MAIN_SCREEN = pygame.display.set_mode(size=(600, 600))
pygame.display.set_caption("Challenge 4: Purple Rain")
CLOCK = pygame.time.Clock()

class Raindrop(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()
        self.x: int = randint(0, 600)
        self.y_speed: int = randint(20, 35)

        # Note: pygame.Surface((width, height))
        self.image: pygame.Surface = pygame.Surface((randint(2,4), randint(10, 35))).convert_alpha()
        self.image.fill(pygame.Color('#4F4D6C'))
        self.rect: pygame.Rect = self.image.get_rect(x=self.x, y=-50)
        
    def kill_rainDroplet(self) -> None:
        if self.rect.y >= 600:
            self.kill()
    
    def update(self) -> None:
        self.rect.y += self.y_speed
        self.y_speed += 0.25
        self.kill_rainDroplet()

RAINDROPS = pygame.sprite.Group()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    MAIN_SCREEN.fill(pygame.Color("#ADA5BD"))

    for _ in range(5):
        RAINDROPS.add(Raindrop())
    RAINDROPS.draw(MAIN_SCREEN)
    RAINDROPS.update()

    pygame.display.update()
    CLOCK.tick(60)