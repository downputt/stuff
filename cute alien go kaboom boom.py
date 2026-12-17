import pygame
import random
import time

pygame.init()

WIDTH = 400
HEIGHT = 400

pygame.display.set_caption("aliens get shot down while rushing earth")
clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
ship = pygame.image.load("images/rocket.png")
ship = pygame.transform.scale(ship, (37.5,46.25))

alien1 = pygame.image.load("images/alien.png")
alien1 = pygame.transform.scale(alien1, (49,49))
alien1_rect = alien1.get_rect()

alien2 = pygame.image.load("images/alien.png")
alien2 = pygame.transform.scale(alien2, (49,49))
alien2_rect = alien2.get_rect()

alien3 = pygame.image.load("images/alien.png")
alien3 = pygame.transform.scale(alien3, (49,49))
alien3_rect = alien3.get_rect()

alien4 = pygame.image.load("images/alien.png")
alien4 = pygame.transform.scale(alien4, (49,49))
alien4_rect = alien4.get_rect()

alien5 = pygame.image.load("images/alien.png")
alien5 = pygame.transform.scale(alien5, (49,49))
alien5_rect = alien5.get_rect()

alien6 = pygame.image.load("images/alien.png")
alien6 = pygame.transform.scale(alien6, (49,49))
alien6_rect = alien6.get_rect()

alien7 = pygame.image.load("images/alien.png")
alien7 = pygame.transform.scale(alien7, (49,49))
alien7_rect = alien7.get_rect()

alien8 = pygame.image.load("images/alien.png")
alien8 = pygame.transform.scale(alien8, (49,49))
alien8_rect = alien8.get_rect()

alien9 = pygame.image.load("images/alien.png")
alien9 = pygame.transform.scale(alien9, (49,49))
alien9_rect = alien9.get_rect()

alien10 = pygame.image.load("images/alien.png")
alien10 = pygame.transform.scale(alien10, (49,49))
alien10_rect = alien10.get_rect()

bullet = pygame.image.load("images/laser.png")
bullet = pygame.transform.scale(bullet, (10,36))
bullet_rect = bullet.get_rect()

shot = False

x = 250
y = 350

speed = 10

running = True

ax = 250
ay = 0

alien1_rect.x = ax
alien2_rect.x = ax
alien3_rect.x = ax
alien4_rect.x = ax
alien5_rect.x = ax
alien6_rect.x = ax
alien7_rect.x = ax
alien8_rect.x = ax
alien9_rect.x = ax
alien10_rect.x = ax
alien1_rect.y = ay
alien2_rect.y = ay
alien3_rect.y = ay
alien4_rect.y = ay
alien5_rect.y = ay
alien6_rect.y = ay
alien7_rect.y = ay
alien8_rect.y = ay
alien9_rect.y = ay
alien10_rect.y = ay

alien1_alive = True
alien2_alive = True
alien3_alive = True
alien4_alive = True
alien5_alive = True
alien6_alive = True


while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    alien1_rect.y += 5
    alien2_rect.y += 6
    alien3_rect.y += 6
    alien4_rect.y += 7
    alien5_rect.y += 7
    alien6_rect.y += 7

    if alien1_rect.y > 400:
        ax = random.randrange(50, 350 , 10)
        alien1_rect.y = 0
        alien1_rect.x = ax
    if alien2_rect.y > 400:
        ax = random.randrange(50, 350 , 10)
        alien2_rect.y = 0
        alien2_rect.x = ax
    if alien3_rect.y > 400:
        ax = random.randrange(50, 350 , 10)
        alien3_rect.y = 0
        alien3_rect.x = ax
    if alien4_rect.y > 400:
        ax = random.randrange(50, 350 , 10)
        alien4_rect.y = 0
        alien4_rect.x = ax
    if alien5_rect.y > 400:
        ax = random.randrange(50, 350 , 10)
        alien5_rect.y = 0
        alien5_rect.x = ax
    if alien6_rect.y > 400:
        ax = random.randrange(50, 350 , 10)
        alien6_rect.y = 0
        alien6_rect.x = ax

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= speed

    if keys[pygame.K_RIGHT]:
        x += speed

    if x > 500:
        x = 0

    if x < 0:
        x = 500

    if bullet_rect.y < 0:
        bullet_rect.y -= 10

    if bullet_rect.colliderect(alien1_rect):
        alien1_alive = False
    if bullet_rect.colliderect(alien2_rect):
        alien2_alive = False
    if bullet_rect.colliderect(alien3_rect):
        alien3_alive = False
    if bullet_rect.colliderect(alien4_rect):
            alien4_alive = False
    if bullet_rect.colliderect(alien5_rect):
            alien5_alive = False
    if bullet_rect.colliderect(alien6_rect):
            alien6_alive = False

    if alien1_alive == False:
        alien1_rect.y = 410
        alien1_alive = True
    
    if alien2_alive == False:
            alien2_rect.y = 410
            alien2_alive = True

    if alien3_alive == False:
            alien3_rect.y = 410
            alien3_alive = True

    if alien4_alive == False:
            alien4_rect.y = 410
            alien4_alive = True

    if alien5_alive == False:
            alien5_rect.y = 410
            alien5_alive = True

    if alien6_alive == False:
            alien6_rect.y = 410
            alien6_alive = True

    if event.type ==pygame.KEYDOWN:
        if event.key==pygame.K_SPACE and shot == False:
            shot = True 

    if shot == True:   
        bullet_rect.y -= 10

    if bullet_rect.y < 0:
         shot = False

    screen.fill((0, 0, 0))
    screen.blit(ship, (x, y))
    if alien1_alive:
        screen.blit(alien1, alien1_rect)
    if alien2_alive:
        screen.blit(alien2, alien2_rect)
    if alien3_alive:
        screen.blit(alien3, alien3_rect)
    if alien4_alive:
        screen.blit(alien4, alien4_rect)
    if alien5_alive:
        screen.blit(alien5, alien5_rect)
    if alien6_alive:
        screen.blit(alien6, alien6_rect)
    if shot == True:
        screen.blit(bullet, bullet_rect)
    pygame.display.flip()
    clock.tick(20)