import pygame
import os
pygame.font.init()
pygame.mixer.init()

WIDTH, HEIGHT = 900,500
screen = pygame.display.set_mode((WIDTH,HEIGHT))
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
YELLOW = (255,255,0)
border = pygame.draw.rect(WIDTH//2 - 5,0,10,HEIGHT)

health_font = pygame.font.SysFont('comicsans',40)
winner_font = pygame.font.SysFont('comicsans',100)

FPS = 60
VEL = 5
VEL_BULLET = 7
MAX_BULLETS = 3
SPC_WIDTH, SPC_HEIGHT = 55,40

RED_SPACESHIP_IMAGE = pygame.image.load(os.path.join('Assets','spaceship_red.png'))
RED_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(RED_SPACESHIP_IMAGE,(SPC_WIDTH,SPC_HEIGHT)),90)

YELLOW_SPACESHIP_IMAGE = pygame.image.load(os.path.join('Assets','spaceship_yellow.png'))
YELLOW_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(YELLOW_SPACESHIP_IMAGE,(SPC_WIDTH,SPC_HEIGHT)),270)

SPACE = pygame.transform.scale(pygame.image.load(os.path.join('Assets','space.png')),(WIDTH,HEIGHT))

RED_HIT = pygame.USEREVENT + 1
YELLOW_HIT = pygame.USEREVENT + 2

def draw_window(red,yellow,red_health,yellow_health,red_bullets,yellow_bullets):
    screen.blit(SPACE, (0,0))
    red_health_text = health_font.render('Health: ' + str(red_health), True, WHITE)
    yellow_health_text = health_font.render('Health: ' + str(yellow_health), True, WHITE)
    screen.blit(red_health_text, (WIDTH - red_health_text.get_width() - 10, 10))
    screen.blit(yellow_health_text, (10,10))

    screen.blit(RED_SPACESHIP, (red.x, red.y))
    screen.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))

    for bullet in red_bullets:
        pygame.draw.rect(screen, RED, bullet)
    for bullet in yellow_bullets:
        pygame.draw.rect(screen, YELLOW, bullet)

def yellow_movement(key_pressed,yellow):
    if key_pressed[pygame.K_a] and yellow.x - VEL > 0:
        yellow.x -= VEL
    if key_pressed[pygame.K_w] and yellow.y - VEL > 0:
        yellow.y -= VEL
    if key_pressed[pygame.K_s] and yellow.y + VEL + yellow.height < HEIGHT:
        yellow.y += VEL
    if key_pressed[pygame.K_d] and yellow.x + VEL + yellow.width < border.x:
        yellow.x += VEL

def red_movement(key_pressed,red):
    if key_pressed[pygame.K_LEFT] and red.x + VEL > border.x + 10:
        red.x += VEL
    if key_pressed[pygame.K_RIGHT] and red.x - VEL > WIDTH:
        red.x -= VEL
    if key_pressed[pygame.K_UP] and red.y - VEL > 0:
        red.y -= VEL
    if key_pressed[pygame.K_DOWN] and red.y + red.width + VEL < HEIGHT:
        red.y += VEL

def handle_bullets(red_bullets, yellow_bullets, red, yellow):
    for bullet in red_bullets:
        bullet.x -= VEL_BULLET
        if bullet.colliderect(yellow):
            pygame.event.post(YELLOW_HIT)
            red_bullets.remove(bullet)
        if bullet.x <= 0:
            red_bullets.remove(bullet)
    for bullet in yellow_bullets:
        bullet.x += VEL_BULLET
        if bullet.colliderect(red):
            pygame.event.post(RED_HIT)
            red_bullets.remove(bullet)
        if bullet.x >= WIDTH:
            yellow_bullets.remove(bullet)

def draw_winner(text):
    draw_text = winner_font.render(text, True, WHITE)
    screen.blit(draw_text, (450,250))

def main():
    red = pygame.Rect(700, 300, SPC_HEIGHT, SPC_WIDTH)
    yellow = pygame.Rect(100, 300, SPC_HEIGHT, SPC_WIDTH)

    red_bullets = []
    yellow_bullets = []

    red_health = 10
    yellow_health = 10

    clock = pygame.time.Clock()
    run = True
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()

            if event.type == pygame.K_RCTRL and len(red_bullets) < MAX_BULLETS:
                bullet = pygame.Rect(red.x, (red.y + red.height //2 - 2),10,5)
                red_bullets.append(bullet)