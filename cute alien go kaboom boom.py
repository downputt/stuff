import pygame
import random

pygame.init()

WIDTH = 500
HEIGHT = 500

pygame.display.set_caption("aliens get shot down while rushing earth")
clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
ship = pygame.image.load("images/rocket.png")
ship = pygame.transform.scale(ship, (37.5,46.25))

alien1 = pygame.image.load("images/alien.png")
alien1 = pygame.transform.scale(alien1, (37.5,46.25))
alien1_rect = alien1.get_rect()

alien2 = pygame.image.load("images/alien.png")
alien2 = pygame.transform.scale(alien2, (37.5,46.25))
alien2_rect = alien2.get_rect()

alien3 = pygame.image.load("images/alien.png")
alien3 = pygame.transform.scale(alien3, (37.5,46.25))
alien3_rect = alien3.get_rect()

alien4 = pygame.image.load("images/alien.png")
alien4 = pygame.transform.scale(alien4, (37.5,46.25))
alien4_rect = alien4.get_rect()

alien5 = pygame.image.load("images/alien.png")
alien5 = pygame.transform.scale(alien5, (37.5,46.25))
alien5_rect = alien5.get_rect()

alien6 = pygame.image.load("images/alien.png")
alien6 = pygame.transform.scale(alien6, (37.5,46.25))
alien6_rect = alien6.get_rect()

alien7 = pygame.image.load("images/alien.png")
alien7 = pygame.transform.scale(alien7, (37.5,46.25))
alien7_rect = alien7.get_rect()

alien8 = pygame.image.load("images/alien.png")
alien8 = pygame.transform.scale(alien8, (37.5,46.25))
alien8_rect = alien8.get_rect()

alien9 = pygame.image.load("images/alien.png")
alien9 = pygame.transform.scale(alien9, (37.5,46.25))
alien9_rect = alien9.get_rect()

alien10 = pygame.image.load("images/alien.png")
alien10 = pygame.transform.scale(alien10, (37.5,46.25))
alien10_rect = alien10.get_rect()

x = 250
y = 400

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

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    alien1_rect.y += 5
    alien2_rect.y += 6
    alien3_rect.y += 7
    alien4_rect.y += 8
    alien5_rect.y += 9
    alien6_rect.y += 10
    alien7_rect.y += 11
    alien8_rect.y += 12
    alien9_rect.y += 13
    alien10_rect.y += 14

    if alien1_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien1_rect.y = 0
        alien1_rect.x = x
    if alien2_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien2_rect.y = 0
        alien2_rect.x = x
    if alien3_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien3_rect.y = 0
        alien3_rect.x = x
    if alien4_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien4_rect.y = 0
        alien4_rect.x = x
    if alien5_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien5_rect.y = 0
        alien5_rect.x = x
    if alien6_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien6_rect.y = 0
        alien6_rect.x = x
    if alien7_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien7_rect.y = 0
        alien7_rect.x = x
    if alien8_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien8_rect.y = 0
        alien8_rect.x = x
    if alien9_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien9_rect.y = 0
        alien9_rect.x = x
    if alien10_rect.y > 500:
        x = random.randrange(0, 500 , 10)
        alien10_rect.y = 0
        alien10_rect.x = x

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= speed

    if keys[pygame.K_RIGHT]:
        x += speed

    if x > 500:
        x = 0

    if x < 0:
        x = 500

    screen.fill((0, 0, 0))
    screen.blit(ship, (x, y))
    screen.blit(alien1, alien1_rect)
    screen.blit(alien2, alien2_rect)
    screen.blit(alien3, alien3_rect)
    screen.blit(alien4, alien4_rect)
    screen.blit(alien5, alien5_rect)
    screen.blit(alien6, alien6_rect)
    screen.blit(alien7, alien7_rect)
    screen.blit(alien8, alien8_rect)
    screen.blit(alien9, alien9_rect)
    screen.blit(alien10, alien10_rect)
    pygame.display.flip()
    clock.tick(20)