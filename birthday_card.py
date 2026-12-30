import pygame
import time

pygame.init()

WIDTH = 700
HEIGHT = 700
screen = pygame.display.set_mode((700, 700))
pygame.display.set_caption(("Birthday Card"))

#loading images - will not be able to see them, keeping them ready to be used whenever needed
image_1 = pygame.image.load("Assets/birthday background.jpg")

#resizing images
image_1 = pygame.transform.scale(image_1, (WIDTH, HEIGHT))

image_2 = pygame.image.load("Assets/Bithday cake.jpg")
image_2 = pygame.transform.scale(image_2, (WIDTH, HEIGHT))

#selecting fonts
font_1 = pygame.font.SysFont("Times New Roman", 70, bold = True, italic = True)
font_2 = pygame.font.SysFont("Arial", 40, italic = True )

while True:
    screen.fill("white")

    #displaying image
    screen.blit(image_1, (0,0))

    #applying the font on text message
    text_1 = font_1.render("Happy", True, "purple")
    text_2 = font_1.render("Birthday", True, "purple")
    #displaying text message on the screen
    screen.blit(text_1, (250, 250))
    screen.blit(text_2, (250, 350))
    pygame.display.update()
    #adding delay 
    time.sleep(2)
  
    screen.blit(image_2, (0,0))
    text_3 = font_2.render("Best Wishes for a bright and happy future", True, "pink")
    screen.blit(text_3, (20, 100))
    pygame.display.update()
    time.sleep(4)



    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)

    pygame.display.update()

    