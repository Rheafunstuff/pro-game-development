import pygame

pygame.init()

WIDTH = 800
HEIGHT = 800
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("New Years Card")

image_1 = pygame.image.load("Happy-New-Year-2027-Card (1).png")
image_1 = pygame.transform.scale(image_1, (WIDTH, HEIGHT))

while True:
    screen.fill("white")

    #displaying image
    screen.blit(image_1, (0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)

    pygame.display.update()

    