import pygame
import random
import sys


pygame.init()
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Shooter")
clock = pygame.time.Clock()


galaxy = pygame.image.load("/Users/apple/Desktop/python 2/Aline shooter/images/galaxy.jpg").convert()
alien_img = pygame.image.load("/Users/apple/Desktop/python 2/Aline shooter/images/alien.png").convert_alpha()
alien2_img = pygame.image.load("/Users/apple/Desktop/python 2/Aline shooter/images/alien2.png").convert_alpha()
alien3_img = pygame.image.load("/Users/apple/Desktop/python 2/Aline shooter/images/alien3.png").convert_alpha()


alien = alien_img.get_rect()
alien2 = alien2_img.get_rect()
alien3 = alien3_img.get_rect()

def move_alien(rect):
    rect.x = random.randint(50, WIDTH - rect.width - 50)
    rect.y = random.randint(50, HEIGHT - rect.height - 50)

move_alien(alien)
move_alien(alien2)
move_alien(alien3)

blue=0
red = 0
pink = 0

message = "Click to shoot!"
message_pos = (400, 10)

time_left = 30.0
font = pygame.font.SysFont(None, 50)


running = True
while running:
    dt = clock.tick(60) / 1000  

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and time_left > 0:
            pos = pygame.mouse.get_pos()
            message_pos = pos

            if alien.collidepoint(pos):
                message = "BAM!"
                pink += 4
                move_alien(alien)

            elif alien3.collidepoint(pos):
                message = "BAM!"
                blue += 2
                move_alien(alien3)

            elif alien2.collidepoint(pos):
                message = "BAM!"
                red += 2
                move_alien(alien2)
            else:
                message = "MISS"

    
    if time_left > 0:
        time_left -= dt
    else:
        message = "GAME OVER!"

    
    screen.blit(galaxy, (0, 0))
    screen.blit(alien_img, alien)
    screen.blit(alien2_img, alien2)
    screen.blit(alien3_img, alien3)

    screen.blit(font.render(f"Blue: {blue}", True, (255, 255, 255)), (30, 60))
    screen.blit(font.render(f"Red: {red}", True, (255, 255, 255)), (30, 110))
    screen.blit(font.render(f"Pink: {pink}", True, (255, 255, 255)), (30, 160))
    screen.blit(font.render(f"Time: {int(time_left)}", True, (255, 255, 255)), (600, 60))
    screen.blit(font.render(message, True, (255, 255, 0)), message_pos)

    pygame.display.flip()
