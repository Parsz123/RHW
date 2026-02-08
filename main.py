import pygame
import sys

WIDTH, HEIGHT = 640, 480

pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("My first game screen")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

rect_width, rect_height = 200, 100
centered_rect = pygame.Rect(0, 0, rect_width, rect_height)
centered_rect.center = (WIDTH // 2, HEIGHT // 2)

font = pygame.font.SysFont(None, 48)
text_surface = font.render("Hello Pygame!", True, BLUE)
text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    pygame.draw.rect(screen, RED, centered_rect)

    screen.blit(text_surface, text_rect)
    
    pygame.display.update()

pygame.quit()
sys.exit()
