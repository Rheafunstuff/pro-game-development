import pygame

pygame.init()

WIDTH = 700
HEIGHT = 700
screen = pygame.display.set_mode((700, 700))
pygame.display.set_caption(("Birthday Card"))

#loading images - will not be able to see them, keeping them ready to be used whenever needed
image_1 = pygame.image.load("Assets/birthday background.jpg")

#resizing images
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

    