import pygame
import random 
pygame.init()
screen_height,screen_width=500,500
display_surface = pygame.display.set_mode(screen_width,screen_height)
pygame.display.set_caption('adding image and backround')
backround_image=pygame.transform.scale(pygame.image.load('background.jpg').convert(),(screen_width,screen_height))
penguin_image=pygame.transform.scale(pygame.image.load('penguin.png').convert_alpha(),(200,200))
penguin_rect=penguin_image.get_rect(center=(screen_width//2,screen_height//2-30))

def game_loop():
    clock=pygame.time.Clock()
    running=True
    while running:
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                running = False

        display_surface.blit(backround_image,(0,0))
        display_surface.blit(penguin_image,penguin_rect)
        
        pygame.display.flip()
        clock.tick(30)

    pygame.quit()

if __name__ =='__main__':
    game_loop()
