import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Temporal Threads")

# Player settings
player_size = 50
player_color = (0, 128, 255)
player_pos = [SCREEN_WIDTH//2, SCREEN_HEIGHT - 2 * player_size]

# Game settings
clock = pygame.time.Clock()
FPS = 30

# Define levels (historical periods)
levels = [
    {"background": BLACK, "obstacles": []},
    {"background": WHITE, "obstacles": [(200, 400, 50, 50), (400, 300, 50, 50)]}
]
current_level = 0

# Player class
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((player_size, player_size))
        self.image.fill(player_color)
        self.rect = self.image.get_rect()
        self.rect.topleft = player_pos
        self.speed = 5

    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

    def change_position(self, x, y):
        self.rect.x = x
        self.rect.y = y

# Initialize player
player = Player()

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # SWITCH LEVELS:
                current_level = (current_level + 1) % len(levels)

    keys = pygame.key.get_pressed()
    player.update(keys)

    # Draw everything
    screen.fill(levels[current_level]["background"])

    for obstacle in levels[current_level]["obstacles"]:
        pygame.draw.rect(screen, (255, 0, 0), obstacle)

    screen.blit(player.image, player.rect.topleft)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
