import pygame
import sys

# -------- USER INPUT --------
try:
    user_speed = float(input("Enter initial speed (e.g., 5): "))
    user_fps = int(input("Enter FPS (e.g., 60): "))
except:
    print("Invalid input! Using default values.")
    user_speed = 5
    user_fps = 60

# -------- INIT --------
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animated Circle with Grid, Axes, and Controls")

# Colors
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
BLACK = (0, 0, 0)
BLUE = (0, 102, 255)

# Font
font = pygame.font.SysFont(None, 24)

# Circle properties
x, y = WIDTH // 2, HEIGHT // 2
radius = 15
speed = user_speed

clock = pygame.time.Clock()

# -------- FUNCTIONS --------
def draw_grid():
    spacing = 40
    for i in range(0, WIDTH, spacing):
        pygame.draw.line(screen, GRAY, (i, 0), (i, HEIGHT))
    for j in range(0, HEIGHT, spacing):
        pygame.draw.line(screen, GRAY, (0, j), (WIDTH, j))

def draw_axes():
    # X axis
    pygame.draw.line(screen, BLACK, (0, HEIGHT // 2), (WIDTH, HEIGHT // 2), 2)
    # Y axis
    pygame.draw.line(screen, BLACK, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2)

    # Labels
    x_label = font.render("X-axis", True, BLACK)
    y_label = font.render("Y-axis", True, BLACK)

    screen.blit(x_label, (WIDTH - 70, HEIGHT // 2 + 10))
    screen.blit(y_label, (WIDTH // 2 + 10, 10))

# -------- MAIN LOOP --------
while True:
    screen.fill(WHITE)

    draw_grid()
    draw_axes()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    # Movement (position control)
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed

    # Speed control
    if keys[pygame.K_w]:
        speed += 0.2
    if keys[pygame.K_s]:
        speed = max(1, speed - 0.2)

    # Keep circle inside window
    x = max(radius, min(WIDTH - radius, x))
    y = max(radius, min(HEIGHT - radius, y))

    # Draw circle
    pygame.draw.circle(screen, BLUE, (int(x), int(y)), radius)

    # Display info
    speed_text = font.render(f"Speed: {round(speed,2)}", True, BLACK)
    fps_text = font.render(f"FPS: {user_fps}", True, BLACK)

    screen.blit(speed_text, (10, 10))
    screen.blit(fps_text, (10, 30))

    pygame.display.flip()
    clock.tick(user_fps)