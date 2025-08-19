import pygame
import random
from settings import WIDTH, HEIGHT, BOTTLE_G_SPEED

class Bottle_g:
    def __init__(self, x, y):
        self.image = pygame.image.load("images/nons.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 200))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed_x = BOTTLE_G_SPEED
        self.speed_y = BOTTLE_G_SPEED // 2
        self.health = 50
        self.alive = True

    def take_damage(self):
        self.health -= 1
        if self.health <= 0:
            self.alive = False

    def move(self):
        self.rect.x += self.speed_x
        if self.rect.left <= 0 or self.rect.right >= WIDTH:
            self.speed_x = -self.speed_x
        self.rect.y += self.speed_y
        if self.rect.top > HEIGHT:
            self.rect.topleft = (random.randint(0, WIDTH - self.rect.width), -self.rect.height)    

    def draw(self, screen):
        if self.alive:
            screen.blit(self.image, self.rect)
            pygame.draw.rect(screen, (255, 0, 0), (self.rect.x, self.rect.y - 10, self.rect.width, 5))
            pygame.draw.rect(screen, (0,255, 0), (self.rect.x, self.rect.y - 10, self.rect.width * (self.health / 50), 5))

 
