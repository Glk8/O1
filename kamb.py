import pygame
import random
from settings import KAMB_SPEED, WIDTH, HEIGHT

class Kamb:
    def __init__(self, x, y):
        # Загрузка изображения бутылки противника
        self.image = pygame.image.load("images/kamb.png")
        self.image = pygame.transform.scale(self.image, (20, 80))  # Масштабирование
        self.rect = self.image.get_rect(topleft=(x, y))
        #self.rect.topleft = (x, -self.rect.height)
        self.speed = KAMB_SPEED

    def move(self):
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.rect.topleft = (random.randint(0, WIDTH), -150)


    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)