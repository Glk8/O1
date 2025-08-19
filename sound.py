import pygame
import pygame.mixer

pygame.mixer.init()
pygame.mixer.set_num_channels(20)
music_1 = True
music_2 = False
music_3 = False
music_4 = False
# Завантаження звуків
shot_s = pygame.mixer.Sound("sounds/open.wav")
broken_s = pygame.mixer.Sound("sounds/broken.wav")
clic_s = pygame.mixer.Sound("sounds/8.mp3")
go_s = pygame.mixer.Sound("sounds/go.mp3")
btf_s = pygame.mixer.Sound("sounds/btf.mp3")
big_s = pygame.mixer.Sound("sounds/big.mp3")
boom_s = pygame.mixer.Sound("sounds/boom.mp3")
bball_s = pygame.mixer.Sound("sounds/bball.mp3")
bat_s = pygame.mixer.Sound("sounds/bat.mp3")

def s_efx(efx):
    sound = efx
    sound.set_volume(0.1)
    sound.play()
    return sound

# Завантаження музичних треків
theam_s = "sounds/jb.mp3"
jump_s = "sounds/jump.mp3"
good_s = "sounds/good.mp3"
select_s = "sounds/4400.mp3"
fox_s = "sounds/fox.mp3"

def play_music(track_path):
    """Функція для відтворення музики"""
    pygame.mixer.music.load(track_path)
    pygame.mixer.music.set_volume(0.2)
    pygame.mixer.music.play(-1)

play_music(theam_s)