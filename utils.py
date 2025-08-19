from settings import *
import pygame

def check_collision(obj1, obj2):
    return obj1.rect.colliderect(obj2.rect)

#def show_end_screen(screen, message):
    screen.fill(GRAPHITE)
    font = pygame.font.Font("fonts/pixel_font.ttf", 36)
    victory_text = font.render(message, True, LIGHT_GREEN)
    thank_you_text = font.render("Thank you for playing!", True, LIGHT_GREEN)
    
    victory_rect = victory_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
    thank_you_rect = thank_you_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
    
    screen.blit(victory_text, victory_rect)
    screen.blit(thank_you_text, thank_you_rect)
    
    pygame.display.flip()
    pygame.time.wait(5000)  # Очікування 5 секунд