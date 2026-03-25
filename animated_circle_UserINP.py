import pygame
import sys
import random
import math

# -------- USER INPUT --------
try:
    user_width = int(input("Enter screen width (e.g., 800): "))
    user_height = int(input("Enter screen height (e.g., 600): "))
    speed = float(input("Enter ball speed (e.g., 5): "))
    radius = int(input("Enter ball radius (e.g., 15): "))
    user_fps = int(input("Enter FPS (e.g., 60): "))
except:
    print("Invalid input! Using default values.")
    user_width, user_height = 800, 600
    speed = 5
    radius = 15
    user_fps = 60

# -------- INIT --------
pygame.init()

WIDTH, HEIGHT = user_width, user_height
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Free Moving Ball")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 102, 255)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 24)
clock = pygame.time.Clock()

# Initial position (center)
x, y = WIDTH // 2, HEIGHT // 2

# Random direction (angle)
angle = random.uniform(0, 2 * math.pi)
dx = math.cos(angle) * speed
dy = math.sin(angle) * speed

# -------- MAIN LOOP --------
while True:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move automatically
    x += dx
    y += dy

    # Bounce off walls
    if x - radius <= 0 or x + radius >= WIDTH:
        dx *= -1
    if y - radius <= 0 or y + radius >= HEIGHT:
        dy *= -1

    # Draw ball
    pygame.draw.circle(screen, BLUE, (int(x), int(y)), radius)

    # Display info
    info1 = font.render(f"Speed: {speed}", True, BLACK)
    info2 = font.render(f"Radius: {radius}", True, BLACK)

    screen.blit(info1, (10, 10))
    screen.blit(info2, (10, 30))

    pygame.display.flip()
    clock.tick(user_fps)