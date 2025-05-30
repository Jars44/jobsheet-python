import pygame
import sys
import random

# Inisialisasi pygame
pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 800, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CodeCombat GUI Simulation")

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GOLD = (255, 215, 0)

# Font
font = pygame.font.SysFont(None, 28)

# Clock
clock = pygame.time.Clock()

# Class Karakter
class Hero:
    def __init__(self):
        self.rect = pygame.Rect(50, 400, 40, 40)
        self.health = 100
        self.gold = 0

    def move(self, dx):
        self.rect.x += dx
        self.rect.x = max(0, min(WIDTH - self.rect.width, self.rect.x))

    def attack(self, enemy):
        if self.rect.colliderect(enemy.rect):
            enemy.health -= 10

    def collect(self, coin):
        if self.rect.colliderect(coin.rect):
            self.gold += coin.value
            return True
        return False

class Enemy:
    def __init__(self, x):
        self.rect = pygame.Rect(x, 400, 40, 40)
        self.health = 50

class Coin:
    def __init__(self, x):
        self.rect = pygame.Rect(x, 420, 20, 20)
        self.value = 10

# Buat objek
hero = Hero()
enemy = Enemy(400)
coin = Coin(random.randint(100, 700))

# Game loop
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Kontrol
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        hero.move(-5)
    if keys[pygame.K_RIGHT]:
        hero.move(5)
    if keys[pygame.K_SPACE]:
        hero.attack(enemy)
        if hero.collect(coin):
            coin = Coin(random.randint(100, 700))

    # Gambar objek
    pygame.draw.rect(screen, BLACK, hero.rect)
    if enemy.health > 0:
        pygame.draw.rect(screen, RED, enemy.rect)
    pygame.draw.rect(screen, GOLD, coin.rect)

    # Info teks
    status_text = font.render(f"HP: {hero.health} | Gold: {hero.gold} | Enemy HP: {enemy.health}", True, BLACK)
    screen.blit(status_text, (20, 20))

    if enemy.health <= 0:
        win_text = font.render("Enemy defeated!", True, GREEN)
        screen.blit(win_text, (WIDTH // 2 - 80, 60))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()