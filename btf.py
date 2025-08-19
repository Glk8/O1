import pygame
import random
from settings import WIDTH, HEIGHT, BTF_SPEED

class Btf:
    def __init__(self, x, y):
        self.image = pygame.image.load("images/time_car.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (200, 80))
        self.rect = self.image.get_rect(midleft=(WIDTH + 50, y))
        self.speed_x = BTF_SPEED
        self.speed_y = BTF_SPEED // 2

    def move(self):
        self.rect.x -= self.speed_x
 

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)