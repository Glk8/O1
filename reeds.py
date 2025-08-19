import pygame
import random
from settings import REEDS_SPEED, WIDTH, HEIGHT

class Reeds:
    def __init__(self, x, y, scale_factor = 0.2):
        # Загрузка изображения бутылки противника
        self.original_image = pygame.image.load("images/reeds.png").convert_alpha()
        self.scale_factor = scale_factor
        self.image = None
        self.rect = None
        self.resize()
        self.visible_height = 0
        self.speed = REEDS_SPEED
        self.rect.topleft = (x, -self.rect.height)

    def resize(self):
        """Збільшує розмір пляшки на вказаний масштаб"""
        width = int(self.original_image.get_width() * self.scale_factor)
        height = int(self.original_image.get_height() * self.scale_factor)
        self.image = pygame.transform.smoothscale(self.original_image, (width, height))
        if self.rect:
            center = self.rect.center
            self.rect = self.image.get_rect(center = center)
        else:
            self.rect = self.image.get_rect()
    
    def increase_size(self, scale_increment = 0.01):
        self.scale_factor += scale_increment
        self.resize()
    
    def reveal(self):
        if self.visible_height < self.rect.height:
            self.visible_height += 5
        self.visible_height = min(self.visible_height, self.rect.height)

    def move(self):
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.rect.topleft = (random.randint(0, WIDTH), -150)

    def draw(self, screen):
        if self.visible_height > 0:
            visible_image = self.image.subsurface((0, self.rect.height - self.visible_height, self.rect.width, self.visible_height))
        
        screen.blit(visible_image, (self.rect.left, self.rect.bottom - self.visible_height))