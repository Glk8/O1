import pygame
import random
from settings import WIDTH, HEIGHT, BBALL_SPEED

class Bball:
    def __init__(self, x, y):
        self.image_original = pygame.image.load("images/bball2.png").convert_alpha()
        self.image_original = pygame.transform.scale(self.image_original, (80, 80))
        self.image = self.image_original
        self.rect = self.image.get_rect(midleft=(WIDTH + 50, y))
        self.speed_x = BBALL_SPEED
        self.speed_y = BBALL_SPEED // 2
        self.angele = 0
        self.rotate_direction = 1

    def move(self):
        self.rect.x -= self.speed_x
        self.angele += 5 * self.rotate_direction
        self.image = pygame.transform.rotate(self.image_original, self.angele)
        self.rect = self.image.get_rect(center=self.rect.center)
    
    def reverse_rotation(self):
        self.rotate_direction *= -1



    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)