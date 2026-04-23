import pygame
import random
import math

# ---------------- INITIALIZE ----------------
pygame.init()
pygame.mixer.init()

# Screen
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Galaxy Defender")

clock = pygame.time.Clock()

# ---------------- LOAD & RESIZE IMAGES ----------------

# Background
background = pygame.image.load("Full-Background.png").convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Player
player_img = pygame.image.load("player.png").convert_alpha()
player_img = pygame.transform.smoothscale(player_img, (64, 64))

# Enemy
enemy_img = pygame.image.load("enemy.png").convert_alpha()
enemy_img = pygame.transform.smoothscale(enemy_img, (64, 64))

# Bullet
bullet_img = pygame.image.load("bullet.png").convert_alpha()
bullet_img = pygame.transform.smoothscale(bullet_img, (20, 40))

# ---------------- LOAD SOUNDS ----------------
laser_sound = pygame.mixer.Sound("Rifleprimary2.ogg")
explosion_sound = pygame.mixer.Sound("DeathFlash.flac")

# ---------------- PLAYER ----------------
player_x = WIDTH // 2 - 32
player_y = HEIGHT - 100
player_speed = 6

# ---------------- ENEMY ----------------
enemy_x = random.randint(0, WIDTH - 64)
enemy_y = random.randint(50, 150)
enemy_speed_x = 4
enemy_drop = 50

# ---------------- BULLET ----------------
bullet_x = 0
bullet_y = player_y
bullet_speed = 10
bullet_state = "ready"

# ---------------- SCORE ----------------
score = 0
font = pygame.font.Font(None, 36)
over_font = pygame.font.Font(None, 72)

# ---------------- FUNCTIONS ----------------

def show_score():
    text = font.render(f"Score : {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

def game_over():
    text = over_font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(text, (200, 250))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    # center bullet properly
    screen.blit(bullet_img, (x + 22, y))

def is_collision(ex, ey, bx, by):
    distance = math.sqrt((ex - bx) ** 2 + (ey - by) ** 2)
    return distance < 30

# ---------------- GAME LOOP ----------------
running = True
while running:

    clock.tick(60)
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Key Press
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                laser_sound.play()
                bullet_x = player_x
                bullet_y = player_y
                fire_bullet(bullet_x, bullet_y)

    # Player Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # Keep player inside screen
    player_x = max(0, min(WIDTH - 64, player_x))

    # Enemy Movement
    enemy_x += enemy_speed_x

    if enemy_x <= 0 or enemy_x >= WIDTH - 64:
        enemy_speed_x *= -1
        enemy_y += enemy_drop

    # Game Over Condition
    if enemy_y > HEIGHT - 120:
        game_over()
        pygame.display.update()
        continue

    # Bullet Movement
    if bullet_state == "fire":
        fire_bullet(bullet_x, bullet_y)
        bullet_y -= bullet_speed

    if bullet_y <= 0:
        bullet_state = "ready"

    # Collision
    if bullet_state == "fire" and is_collision(enemy_x, enemy_y, bullet_x, bullet_y):
        explosion_sound.play()
        bullet_state = "ready"
        score += 1
        enemy_x = random.randint(0, WIDTH - 64)
        enemy_y = random.randint(50, 150)

    # Draw Player & Enemy
    screen.blit(player_img, (player_x, player_y))
    screen.blit(enemy_img, (enemy_x, enemy_y))

    show_score()
    pygame.display.update()

pygame.quit()