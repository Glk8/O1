import pygame
import cv2
import time
from ffpyplayer.player import MediaPlayer
from settings import *

clock = pygame.time.Clock()
# Функция для отображения счета
def draw_score(screen, score):
    font = pygame.font.Font("fonts/pixel_font.ttf", 24)  # Шрифт в стиле Digger
    score_text = f"SCORE: {score}"
    text_surface = font.render(score_text, True, LIGHT_GREEN)
    text_rect = text_surface.get_rect(topright=(WIDTH - 10, 10))
    screen.blit(text_surface, text_rect)

# Функция для отображения уровня
def draw_level(screen, level):
    font = pygame.font.Font("fonts/pixel_font.ttf", 24)
    level_text = f"LEVEL: {level}"
    text_surface = font.render(level_text, True, LIGHT_GREEN)
    text_rect = text_surface.get_rect(topleft=(10, 10))
    screen.blit(text_surface, text_rect)

image_start_time = 0
show_image = False

def show_credits(screen):
    font = pygame.font.Font(None, 40)
    credits_text = [
        "BOTTLE GAME",
        "",
        "Congratulations!!!",
        "You have reached 100 level of the game!",
        "I hope you enjoyed it",
        "",
        "Created by Eugene",
        "Design : Eugene",
        "Grafics efects: Eugene",
        "Ideas : Eugene, Tanya",
        "Music : Eugene",
        "Sound sfx: Eugene",
        "Code : Eugene",
        "Special Thanks:",
        "Tanya",
        "My freands",
        "При створенні - жодна пляшка не постраждала",
        "Eugene Games",
        "Press ENTER to exit",
        "(=^.^=)"
    ]

    # Создаем список рендеренных текстов
    text_surfaces = [font.render(line, True, (0, 255, 126)) for line in credits_text]

    # Начальная позиция текстов (ниже экрана)
    y_pos = HEIGHT

    running = True
    while running:
        screen.fill((0, 0, 0))  # Черный фон
        
        # Отрисовка текстов на экране
        for i, text_surface in enumerate(text_surfaces):
            screen.blit(text_surface, (WIDTH // 2 - text_surface.get_width() // 2, y_pos + i * 50))
        
        y_pos -= 1  # Двигаем текст вверх
        
        pygame.display.flip()
        clock.tick(60)

        # Проверка выхода
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                running = False  # Выход из титров
                #pygame.quit()

def show_logo(screen, logo_path, duration = 3):
    screen = pygame.display.set_mode((700, HEIGHT))
    logo = pygame.image.load(logo_path)
    logo = pygame.transform.scale(logo, (700 , HEIGHT))
    screen.fill((0, 0, 0))
    screen.blit(logo, (0, 0))
    pygame.display.flip()
    pygame.time.delay(duration * 2000)
    pygame.quit()

def image (path_image, screen):
    global image_start_time, show_image
    if show_image:
        s_image = pygame.image.load(path_image)
        print("1")
        
        print("2")
        s_rect = s_image.get_rect(center = (WIDTH // 2, HEIGHT // 2))
        print("3")
        image_start_time = time.time()
        print("4")
        show_image = True
        if time.time() - image_start_time < 5:
            print("5")
            screen.blit(s_image, s_rect.topleft)
            pygame.display.update()
            print("6")
        else:
            print("111111")
            show_image = False

def play_intro(logo, scale = 0.5): 
    cap = cv2.VideoCapture(logo) 
    player = MediaPlayer(logo)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) * scale) 
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) * scale) 
    screen = pygame.display.set_mode((width, height)) 
    clock = pygame.time.Clock() 

    pygame.mixer.music.stop()


    running = True 
    while running: 
        ret, frame = cap.read() 
        
        if not ret or frame is None: 
            break 
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) 
        frame = pygame.surfarray.make_surface(frame.swapaxes(0, 1)) 
        frame = pygame.transform.scale(frame, (width, height))
        screen.blit(frame, (0, 0)) 

        pygame.display.update()

        audio_frame, val = player.get_frame()
        if val == "oef":
            break 
 
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN: 
                cap.release()
        clock.tick(30)
 
    cap.release() 
    player.close_player()


    pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.mixer.music.play()