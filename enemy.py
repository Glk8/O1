import pygame
import random
from settings import ENEMY_SPEED, WIDTH, HEIGHT

class Enemy:
    def __init__(self, x, y):
        # Загрузка изображения бутылки противника
        self.image = pygame.image.load("images/enemy_bottle.png")
        self.image = pygame.transform.scale(self.image, (25, 75))  # Масштабирование
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = ENEMY_SPEED

    def move(self):
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.rect.topleft = (random.randint(0, WIDTH), -150)

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)