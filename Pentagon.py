import pygame

pygame.init()
WIDTH, HEIGHT = 1000, 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pentagon")
clock = pygame.time.Clock()
running = True
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(CYAN)

    pygame.draw.polygon(screen, BLUE,[(200,200), (300,200), (320,250), (250,300), (180,250)]) #Pentagon
    pygame.draw.polygon(screen, BLACK, [(700,700), (750,700), (770,720), (770,740), (750,760), (700,760), (680,740), (680,720)]) #octagan


    pygame.display.flip()
    clock.tick(60)

pygame.quit()