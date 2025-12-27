import os
import pygame, random

pygame.init()
pygame.mixer.init()
base_path = os.path.abspath(os.path.dirname(__file__))

screen = pygame.display.set_mode((500, 500))

# load background image (place bg.jpg in same folder as this file)
_bg_path = os.path.join(base_path, "bg.jpg")
try:
    bg = pygame.image.load(_bg_path).convert()
    bg = pygame.transform.scale(bg, (500, 500))
except Exception:
    bg = None

# load background music (place bg.mp3 / bg.ogg / bg.wav in same folder)
_music_path = os.path.join(base_path, "bg.mp3")
if os.path.exists(_music_path):
    try:
        pygame.mixer.music.load(_music_path)
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
    except Exception:
        pass

player = pygame.Rect(250, 400, 30, 30)
enemies = [pygame.Rect(random.randint(0,470), random.randint(0,300), 30, 30) for _ in range(7)]
score = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    keys = pygame.key.get_pressed()

    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player.x > 0:
        player.x -= 1
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player.x < 470:
        player.x += 1
    if (keys[pygame.K_UP] or keys[pygame.K_w]) and player.y > 0:
        player.y -= 1
    if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and player.y < 470:
        player.y += 1

 
    if bg:
        screen.blit(bg, (0, 0))
    else:
        screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (0, 255, 0), player)
    
    for enemy in enemies[:]:
        pygame.draw.rect(screen, (255, 0, 0), enemy)
        if player.colliderect(enemy):
            score += 1
            enemies.remove(enemy)
            enemies.append(pygame.Rect(random.randint(0,470), random.randint(0,300), 30, 30))
    
    font = pygame.font.SysFont(None, 36)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    
    pygame.display.flip()