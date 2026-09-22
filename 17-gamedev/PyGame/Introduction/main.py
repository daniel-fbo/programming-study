import pygame
from sys import exit

pygame.init()
screen = pygame.display.set_mode((800,400))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()
test_font = pygame.font.Font('fonts/PixelType.ttf', 22)

sky_surface = pygame.image.load("graphics/resultado.png")
ground_surface = pygame.image.load("graphics/resultado2.png")
text_surface = test_font.render('Runner', False,'Blue')

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.blit(sky_surface, (0,0))
    screen.blit(ground_surface, (0,300))
    screen.blit(text_surface, (200,20))

    pygame.display.update()
    clock.tick(60)