import pygame

class Explosion:
    def __init__(self, x, y):
        self.frames = [pygame.image.load(f"images/explosion/b{i}.png").convert_alpha() for i in range(1, 6)]
        self.frames = [pygame.transform.scale(frame, (50, 75)) for frame in self.frames]  # Изменить размер, если нужно
        self.index = 0
        self.image = self.frames[self.index]
        self.rect = self.image.get_rect(center=(x, y))
        self.finished = False  # Флаг для завершения анимации
        self.frame_delay = 5  # Задержка между кадрами
        self.frame_counter = 0

    def update(self):
        # Обновление кадров анимации
        self.frame_counter += 1
        if self.frame_counter >= self.frame_delay:
            self.frame_counter = 0
            self.index += 1
            if self.index < len(self.frames):
                self.image = self.frames[self.index]
            else:
                self.finished = True

    def draw(self, screen):
        if not self.finished:
            screen.blit(self.image, self.rect)