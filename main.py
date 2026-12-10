import pygame

pygame.init()

#creating screen
WIDTH = 500
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pink Window")

#Creating an infinite loop so that the screen stays and does not go away
while True:
    screen.fill("pink")

    #handling quit action
    for action in pygame.event.get():
        if action.type == pygame.QUIT:
            pygame.quit()
            #first QUIT is name of the event, quit() is a function to stop
            exit(0)




    #updating screen display for showing all the changes
    #this instruction will be the last one in the loop
    pygame.display.update()