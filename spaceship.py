import pygame
import random
import math

# Initialize
screen_width = 800
screen_height = 600
enemy_width, enemy_height = 64, 64
pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("spaceship.png")
pygame.display.set_icon(icon)

# Background
background = pygame.image.load("space1.jpg")

# Sounds
bullet_sound = pygame.mixer.Sound("bulletfire.wav")
gameover_sound = pygame.mixer.Sound("gameover.wav")
complete_sound = pygame.mixer.Sound("gamecomplete.wav")
explosion_sound = pygame.mixer.Sound("explosion.wav")

# Fonts
font = pygame.font.Font("freesansbold.ttf", 32)
over_font = pygame.font.Font("freesansbold.ttf", 64)
button_font = pygame.font.Font(None, 36)

# Player 1
playerImg = pygame.image.load("spacecraft.png")
playerX, playerY = screen_width / 2.16, screen_height / 1.25
playerX_change, playerY_change = 0, 0

# Player 2 (for multiplayer)
player2Img = pygame.image.load("spacecraft.png")
player2X, player2Y = screen_width / 2.66, screen_height / 1.25
player2X_change, player2Y_change = 0, 0

# Enemies
EnemyImg, EnemyX, EnemyY, EnemyX_change, EnemyY_change = [], [], [], [], []
no_of_enemies = 6

# Bullets
BulletImg = pygame.image.load("Bullet.png")
bullets = []  # [x, y, shooter]
BulletY_change = 2

# Game variables
score_value = 0
game_over = False
game_started = False
dual_mode = False  # single / multiplayer

def setup_enemies():
    EnemyImg.clear()
    EnemyX.clear()
    EnemyY.clear()
    EnemyX_change.clear()
    EnemyY_change.clear()
    for _ in range(no_of_enemies):
        EnemyImg.append(pygame.image.load("Alien.png"))
        EnemyX.append(random.randint(0, screen_width - enemy_width))
        EnemyY.append(random.randint(enemy_height, int(screen_height * 0.25)))
        EnemyX_change.append(0.5)  # slower side movement
        EnemyY_change.append(15)  # smaller downward step


def player(x, y):
    screen.blit(playerImg, (x, y))


def player2(x, y):
    screen.blit(player2Img, (x, y))


def fire_bullet(x, y, shooter):
    if len(bullets) < 5:
        bullet_sound.play()
        bullets.append([x + 16, y + 10, shooter])


def move_bullets():
    for bullet in bullets[:]:
        bullet[1] -= BulletY_change
        if bullet[1] <= 0:
            bullets.remove(bullet)
        else:
            screen.blit(BulletImg, (bullet[0], bullet[1]))


def isCollision(ex, bx, ey, by):
    return math.hypot(ex - bx, ey - by) < 27

def Showscore():
    score = font.render(f"Score: {score_value}", True, (255, 255, 255))
    screen.blit(score, (10, 10))

def GameOverText():
    over = over_font.render("GAME OVER!", True, (255, 255, 255))
    text_rect = over.get_rect(center=(screen_width // 2, screen_height // 2))
    screen.blit(over, text_rect)

def draw_restart_button():
    pygame.draw.rect(screen, (0, 255, 0), (340, 360, 120, 50), border_radius=10)
    restart_text = button_font.render("Restart", True, (0, 0, 0))
    screen.blit(restart_text, (365, 375))

    pygame.draw.rect(screen, (0, 255, 0), (340, 430, 120, 50), border_radius=10)
    main_menu_text = button_font.render("Menu", True, (0, 0, 0))
    screen.blit(main_menu_text, (365, 445))

def draw_start_menu():
    title = over_font.render("SPACE INVADERS", True, (255, 255, 255))
    screen.blit(title, (150, 180))
    # Single Player button
    pygame.draw.rect(screen, (0, 255, 0), (280, 320, 220, 50), border_radius=10)
    single_text = button_font.render("Single Player", True, (0, 0, 0))
    screen.blit(single_text, (310, 335))
    # Multiplayer button
    pygame.draw.rect(screen, (0, 200, 255), (280, 390, 220, 50), border_radius=10)
    multi_text = button_font.render("Multiplayer", True, (0, 0, 0))
    screen.blit(multi_text, (320, 405))


def is_mouse_over_rect(mouse_pos, rect):
    x, y, w, h = rect
    return x <= mouse_pos[0] <= x + w and y <= mouse_pos[1] <= y + h

def reset_game(dual=False):
    global playerX, playerY, score_value, bullets, game_over, dual_mode, player2X, player2Y, game_started
    playerX, playerY = screen_width / 2.16, screen_height / 1.25
    score_value = 0
    bullets.clear()
    game_over = False
    dual_mode = dual
    game_started = True
    player2X, player2Y = screen_width / 2.66, screen_height / 1.25
    setup_enemies()


setup_enemies()

running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_started:
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if is_mouse_over_rect(pos, (280, 320, 220, 50)):
                    reset_game(False)
                elif is_mouse_over_rect(pos, (280, 390, 220, 50)):
                    reset_game(True)

        elif not game_over:
            if event.type == pygame.KEYDOWN:
                # Player 1
                if event.key == pygame.K_LEFT:
                    playerX_change = -1
                if event.key == pygame.K_RIGHT:
                    playerX_change = 1
                if event.key == pygame.K_UP:
                    playerY_change = -1
                if event.key == pygame.K_DOWN:
                    playerY_change = 1
                if event.key == pygame.K_SPACE:
                    fire_bullet(playerX, playerY, 1)

                # Player 2 (in multiplayer)
                if dual_mode:
                    if event.key == pygame.K_a:
                        player2X_change = -1    
                    if event.key == pygame.K_d:
                        player2X_change = 1
                    if event.key == pygame.K_w:
                        player2Y_change = -1
                    if event.key == pygame.K_s:
                        player2Y_change = 1
                    if event.key == pygame.K_1:
                        fire_bullet(player2X, player2Y, 2)

            if event.type == pygame.KEYUP:
                if event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                    playerX_change = 0
                if event.key in [pygame.K_UP, pygame.K_DOWN]:
                    playerY_change = 0
                if dual_mode and event.key in [pygame.K_a, pygame.K_d]:
                    player2X_change = 0
                if dual_mode and event.key in [pygame.K_w, pygame.K_s]:
                    player2Y_change = 0
    
        else:
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                # Restart button
                if is_mouse_over_rect(pos, (340, 360, 120, 50)):
                    reset_game(dual_mode)
                # Menu button
                elif is_mouse_over_rect(pos, (340, 430, 120, 50)):
                    # Go back to main menu
                    game_over = False
                    game_started = False
                    bullets.clear()

    # ================= GAME LOGIC =================
    if not game_started:
        draw_start_menu()

    elif not game_over:
        playerX += playerX_change
        playerX = max(0, min(screen_width - 64, playerX))
        playerY += playerY_change
        playerY = max(screen_height / 1.5, min(screen_height - 64, playerY))

        if dual_mode:
            player2X += player2X_change
            player2Y += player2Y_change
            player2X = max(0, min(screen_width - 64, player2X))
            player2Y = max(screen_height / 1.5, min(screen_height - 64, player2Y))

        for i in range(no_of_enemies):
            if EnemyY[i] > screen_height / 1.8:
                gameover_sound.play()
                game_over = True
                break

            EnemyX[i] += EnemyX_change[i]
            if EnemyX[i] <= 0:
                EnemyX_change[i] = 0.5
                EnemyY[i] += EnemyY_change[i]
            elif EnemyX[i] >= screen_width - enemy_width:
                EnemyX_change[i] = -0.5
                EnemyY[i] += EnemyY_change[i]

            # Collision detection
            for bullet in bullets[:]:
                if isCollision(EnemyX[i], bullet[0], EnemyY[i], bullet[1]):
                    bullets.remove(bullet)
                    explosion_sound.play()
                    score_value += 1
                    EnemyX[i] = random.randint(0, 735)
                    EnemyY[i] = random.randint(50, 150)
                    break

            screen.blit(EnemyImg[i], (EnemyX[i], EnemyY[i]))

        move_bullets()
        player(playerX, playerY)
        if dual_mode:
            player2(player2X, player2Y)
        Showscore()

        # Game complete condition
        if score_value >= 50:
            print("")
            complete_sound.play()
            game_over = True

    else:
        GameOverText()
        draw_restart_button()

    pygame.display.update()