import pygame
from math import pi as PI

# Initialize Pygame
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pygame Shapes")
clock = pygame.time.Clock()

"""
Define colors as constants for better readability.
Colors are defined using RGB values.
"""
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
SEA_GREEN = (46, 139, 87)
PURPLE = (128, 0, 128)
MAROON = (128, 0, 0)
WINE_RED = (128, 0, 32)
SKY_BLUE = (135, 206, 235)
ORANGE = (255, 165, 0)

# Fill the background with white
screen.fill(WHITE)
pygame.draw.rect(screen, BLUE, (400, 500, 400, 500),0)
pygame.draw.polygon(screen, RED, [(400,100),(350,200),(450,200)], 0)
pygame.draw.circle(screen, ORANGE, (100, 100), 50, 0)
pygame.display.update()
while True:
    # Process player inputs.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
    clock.tick(60)     