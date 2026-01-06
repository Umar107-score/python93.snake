


import pygame
import random

pygame.init()

WIDTH = 700
HEIGHT = 700
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('ЗМЕЙКА ПУЗОН счёт размера')

clock = pygame.time.Clock()

snake = [(200, 200)]
direction = (CELL, 0)

food = (
    random.randrange(0, WIDTH, CELL),
    random.randrange(0, HEIGHT, CELL)
)

font = pygame.font.SysFont(None, 30)

running = True
while running:
    clock.tick(5)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and direction != (0, CELL):
                direction = (0, -CELL)
            if event.key == pygame.K_s and direction != (0, -CELL):
                direction = (0, CELL)
            if event.key == pygame.K_a and direction != (CELL, 0):
                direction = (-CELL, 0)
            if event.key == pygame.K_d and direction != (-CELL, 0):
                direction = (CELL, 0)

    head_x, head_y = snake[0]
    new_head = (head_x + direction[0], head_y + direction[1])

    if new_head in snake:
        break

    if new_head[0] < 0 or new_head[0] >= WIDTH or new_head[1] < 0 or new_head[1] >= HEIGHT:
        break

    snake.insert(0, new_head)

    if new_head == food:
        food = (
            random.randrange(0, WIDTH, CELL),
            random.randrange(0, HEIGHT, CELL)
        )
    else:
        snake.pop()

    screen.fill((0, 0, 0))

    for part in snake:
        pygame.draw.rect(screen, (0, 255, 0), (part[0], part[1], CELL, CELL))

    pygame.draw.rect(screen, (255, 0, 0), (food[0], food[1], CELL, CELL))

    score = len(snake) - 1
    screen.blit(font.render("Счёт: " + str(score), True, (255, 255, 255)), (10, 10))

    pygame.display.update()

pygame.quit()

