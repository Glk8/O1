import pygame
from sound import *
from settings import WIDTH, HEIGHT

def select_bottle():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Eugene Games")

    play_music(select_s)
    # Список пляшок
    bottle_paths = [
        "images/player_bottle.png",
        "images/varvar.png",
        "images/asahi.png"
    ]

    # Завантажуємо зображення
    bottle_images = [pygame.image.load(path) for path in bottle_paths]
    bottle_images = [pygame.transform.scale(img, (75, 275)) for img in bottle_images]

    # Позиції
    positions = [(WIDTH // 4, HEIGHT // 2), (WIDTH // 2, HEIGHT // 2), (3 * WIDTH // 4, HEIGHT // 2)]
    selected_index = 0  

    running = True
    while running:
        screen.fill((30, 30, 30))

        for i, img in enumerate(bottle_images):
            if i == selected_index:
                scaled_img = pygame.transform.scale(img, (90, 330))  
                rect = scaled_img.get_rect(center=positions[i])
                pygame.draw.rect(screen, (255, 255, 255), rect.inflate(10, 10), 3)  
            else:
                scaled_img = img
                rect = scaled_img.get_rect(center=positions[i])

            screen.blit(scaled_img, rect.topleft)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    clic_s.play()
                    selected_index = (selected_index - 1) % len(bottle_paths)
                if event.key == pygame.K_RIGHT:
                    clic_s.play()
                    selected_index = (selected_index + 1) % len(bottle_paths)
                if event.key == pygame.K_RETURN:

                    return bottle_paths[selected_index]  # Повертаємо шлях до вибраного зображення