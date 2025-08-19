import pygame
import random
import pygame.mixer
from settings import *
from gift import *
from player import Player
from enemy import Enemy
from cork import Cork
from bottle_g import Bottle_g
from utils import check_collision
from explosion import Explosion
from reeds import Reeds
from kamb import Kamb
from sound import *
from graphics import *
from gift import *
from btf import Btf
from bball import Bball


play_intro("images/logo.mp4", scale = 0.8)


# Инициализация Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Eugene Games")
clock = pygame.time.Clock()

player_image_path = select_bottle()

# Игровые объекты
player = Player(WIDTH // 2, HEIGHT - 85, player_image_path)
enemies = [Enemy(random.randint(0, WIDTH - 50), random.randint(-100, 0))]  # Список врагов
bottle_g = Bottle_g(WIDTH // 2 - 50, HEIGHT // 2 - 100)
reedes = [Reeds(random.randint(0, WIDTH - 50), random.randint(-100, 0))]
kambs = [Kamb(random.randint(0, WIDTH - 50), random.randint(-100, 0))]
reeds_scale_factor = 0.5
corks = []  # Список пробок
btfs = []
bballs = []
level_up_flag = False  # Флаг для контроля повышения уровня
next_level_score = LEVEL_UP_SCORE
penalty_score = PENALTY_POINT
shooting = False
last_shoting_time = 0
victory_message = ""
victory_time = 0
hit = 0
bonus_score = 5
big_point = 0
explosions = []




def restart_game():
    """Сбрасывает игру до начального состояния"""
    global score, level, penalty, next_level_score, enemies, corks, kambs, reedes, bottle_g

    boom_s.play()
    score = 0
    level = 1
    penalty = 0
    next_level_score = LEVEL_UP_SCORE
    enemies = [Enemy(random.randint(0, WIDTH - 50), random.randint(-100, 0))]
    corks = []
    kambs = [Kamb(random.randint(0, WIDTH - 50), random.randint(-100, 0))]
    reedes = [Reeds(random.randint(0, WIDTH - 50), random.randint(-100, 0))]
    bottle_g.alive = False
    play_music(theam_s)
    reeds_scale_factor = 0.5


# Переменные состояния игры
score = 0
level = 1
penalty = 0

bottle_g.alive = False

play_music(theam_s)

# Основной игровой цикл
running = True

while running:

    # Текущее время
    current_time = pygame.time.get_ticks()

    # Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    # Движение игрока
    player.move(keys)
    
    
    # Check pressed
    if keys[pygame.K_SPACE] and current_time - last_shoting_time >= SHOT_INTERVAL:
        corks.append(Cork(player.rect.centerx, player.rect.top))
        last_shoting_time = current_time
        s_efx(shot_s)
        if shooting == False:
            shooting = True

    # Обновляем положение пробок
    for cork in corks[:]:
        cork.move()
        if cork.rect.bottom < 0:  # Если пробка вышла за экран
            corks.remove(cork)
            shooting = False

            continue

        cork_hit = False

        for btf in btfs[:]:
                if not cork_hit and check_collision(cork, btf):
                    go_s.play()
                    btfs.remove(btf)
                    cork_hit = True
                    corks.remove(cork)
                    restart_game()
                    break

        for bball in bballs[:]:
                if not cork_hit and check_collision(cork, bball):
                    bball_s.play()
                    bball.reverse_rotation()
                    cork_hit = True
                    corks.remove(cork)
                    bball.speed_x = -bball.speed_x
                    hit += 1
                    bball.speed_x *= 1.05
                    if hit == 5:
                        score += 5
                        hit = 0
                        #bballs = []

                        break

        # Проверка столкновений с врагами
        for enemy in enemies[:]:
            if not cork_hit and check_collision(cork, enemy):
                score += 1
                cork_hit = True
                s_efx(broken_s)
                corks.remove(cork)
                explosions.append(Explosion(enemy.rect.centerx, enemy.rect.centery)) #animation explosion
                enemies.remove(enemy)  # Удаляем бутылку
                enemies.append(Enemy(random.randint(0, WIDTH - 50), random.randint(-100, 0)))  # Добавляем нового бутылку
                break  # Прерываем, чтобы избежать ошибок

        for reeds in reedes[:]:
            if not cork_hit and check_collision(cork, reeds):
                score += 2
                
                cork_hit = True
                s_efx(broken_s)
                corks.remove(cork)
                explosions.append(Explosion(reeds.rect.centerx, reeds.rect.centery)) #animation explosion
                save_scale_factor = reeds.scale_factor
                reedes.remove(reeds)  # Удаляем бутылку
                new_reeds = Reeds(random.randint(0, WIDTH - 50), random.randint(-100, 0), scale_factor = save_scale_factor)
                reedes.append(new_reeds)
                break  # Прерываем, чтобы избежать ошибок

        for kamb in kambs[:]:
            if not cork_hit and check_collision(cork, kamb):
                score -= 1
                penalty += 1
                cork_hit = True
                s_efx(broken_s)
                corks.remove(cork)
                explosions.append(Explosion(kamb.rect.centerx, kamb.rect.centery)) #animation explosion
                kambs.remove(kamb)  # Удаляем бутылку
                kambs.append(Kamb(random.randint(0, WIDTH - 50), random.randint(-100, 0)))

        

        if not cork_hit and bottle_g.alive and bottle_g.rect.colliderect(cork.rect):
            bottle_g.take_damage()
            corks.remove(cork)
            cork_hit = True
           

    # Движение бутылок
    for enemy in enemies:
        enemy.move()
    
    for kamb in kambs:
        kamb.move()
    
    for reeds in reedes:
        reeds.move()
    
    for btf in btfs:
        btf.move()

    for bball in bballs:
        bball.move()
    


    bottle_g.move()
    
    if bottle_g.health == 1:
        boom_s.play()
        big_point = 1
        kambs = [Kamb(random.randint(0, WIDTH - 50), random.randint(-100, 0))]
        bottle_g.health = 0
        for i in range(3):
            kambs.append(Kamb(random.randint(0, WIDTH - 50), random.randint(-100, 0)))
    
    if big_point == 1:
        score += bonus_score*5
        big_point = 0
     
        

    if penalty >= penalty_score:
        kambs.append(Kamb(random.randint(0, WIDTH - 50), random.randint(-100, 0)))
        penalty_score += PENALTY_POINT



    # Повышение уровня
    if score >= next_level_score:
        level += 1
        next_level_score += LEVEL_UP_SCORE
        
        if len(enemies) < 15:
            enemies.append(Enemy(random.randint(0, WIDTH - 50), random.randint(-100, 0)))

        if level == 80 or level == 95:  # Video from youtube
            import webbrowser
            webbrowser.open("https://youtu.be/hPf2e2_eJx0?t=95")

        if level % 30 == 0: #BIG CAN Returne!
            big_s.play()
            bottle_g.alive = True
            bottle_g.health = 55
        
        #if level == 2:
        #    image("images/marty.png", screen)

        if level == 70 or level == 90:
            btf_s.play()
            btfs.append(Btf(WIDTH + 50, HEIGHT // 2 - 100))

        if level == 30:
            play_music(jump_s)
        if level == 60:
            play_music(good_s)
        if level == 90:
            play_music(fox_s)

        if level == 100:
            play_music(select_s)
            show_credits(screen)
            show_logo(screen, "images/UG_2025.jpg")

        for reeds in reedes:
            reeds.increase_size(0.01)
        reeds_scale_factor += 0.01

        if level % 8 == 0:
            bat_s.play()
            bballs.append(Bball(WIDTH + 50, HEIGHT // 2 - 100))
        
            

    # Сброс флага
    if score % LEVEL_UP_SCORE != 0:
        level_up_flag = False


    # Отрисовка объектов на экране
    screen.fill(GRAPHITE)  # Очистка экрана
    player.draw(screen)

    if bottle_g.alive:
        bottle_g.draw(screen)
    
    for btf in btfs:
        btf.draw(screen)
    for enemy in enemies:
        enemy.draw(screen)
    for reeds in reedes:
        reeds.reveal()
        reeds.draw(screen)
    for kamb in kambs:
        kamb.draw(screen)
    for cork in corks:
        cork.draw(screen)
    for bball in bballs:
        bball.draw(screen)
    for explosion in explosions[:]:
        explosion.update()
        explosion.draw(screen)
        if explosion.finished:
            explosions.remove(explosion)    


    # Отображение счета и уровня
    draw_score(screen, score)
    draw_level(screen, level)



    # Обновление экрана
    pygame.display.flip()
    clock.tick(60)

# Завершение игры
pygame.quit()