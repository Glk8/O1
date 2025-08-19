import pygame
from settings import CORK_SPEED

class Cork:
    def __init__(self, x, y):
        # Загрузка изображения пробки
        self.image = pygame.image.load("images/cork.png")
        self.image = pygame.transform.scale(self.image, (10, 20))  # Масштабирование
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = CORK_SPEED

    def move(self):
        self.rect.move_ip(0, self.speed)

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)