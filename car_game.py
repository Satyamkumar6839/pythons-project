import pygame
import random

pygame.init()

width = 500
height = 600

game = pygame.display.set_mode((width,height))
pygame.display.set_caption("Car Racing Game")

white = (255,255,255)
red = (255,0,0)
blue = (0,0,255)
black = (0,0,0)

car_width = 50
car_height = 100

player_x = 225
player_y = 500

enemy_x = random.randint(0,450)
enemy_y = -100
enemy_speed = 5

clock = pygame.time.Clock()

running = True

while running:

    game.fill(white)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_x -= 50
            if event.key == pygame.K_RIGHT:
                player_x += 50

    enemy_y += enemy_speed

    if enemy_y > height:
        enemy_y = -100
        enemy_x = random.randint(0,450)

    pygame.draw.rect(game, blue, (player_x,player_y,car_width,car_height))
    pygame.draw.rect(game, red, (enemy_x,enemy_y,car_width,car_height))

    if player_y < enemy_y + car_height and player_y + car_height > enemy_y:
        if player_x < enemy_x + car_width and player_x + car_width > enemy_x:
            print("Game Over")
            running = False

    pygame.display.update()
    clock.tick(30)

pygame.quit()