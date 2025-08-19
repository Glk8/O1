import pygame
from settings import PLAYER_SPEED, WIDTH, HEIGHT

class Player:
    def __init__(self, x, y, imag_path):
        # Загрузка изображения бутылки игрока
        self.image = pygame.image.load(imag_path)
        self.image = pygame.transform.scale(self.image, (25, 75))  # Масштабирование
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = PLAYER_SPEED

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.move_ip(-self.speed, 0)
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.move_ip(self.speed, 0)

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)