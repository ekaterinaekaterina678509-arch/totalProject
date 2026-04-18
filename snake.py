import pygame
import random
import sys

pygame.init()
pygame.font.init()

WIDTH, HEIGHT = 900, 900
GRID_SIZE = 15
CELL_SIZE = WIDTH // GRID_SIZE
FPS = 8

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")
clock = pygame.time.Clock()

def generate_food(snake):
    while True:
        food = (random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1))
        if food not in snake:
            return food

def reset_game():
    snake = [(5, 5)]
    direction = (1, 0)
    previous_direction = (1, 0)
    food = generate_food(snake)
    score = 0
    return snake, direction, previous_direction, food, score

def game_over_screen():
    font_big = pygame.font.SysFont(None, 80)
    font_small = pygame.font.SysFont(None, 50)

    button_rect = pygame.Rect(350, 450, 200, 70)

    while True:
        screen.fill((0, 0, 0))

        text = font_big.render("GAME OVER", True, (255, 0, 0))
        screen.blit(text, (250, 250))

        pygame.draw.rect(screen, (0, 200, 0), button_rect)

        btn_text = font_small.render("Заново", True, (0, 0, 0))
        screen.blit(btn_text, (388, 463))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    return "restart"

while True:
    snake, direction, previous_direction, food, score = reset_game()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                new_direction = direction

                if event.key == pygame.K_UP:
                    new_direction = (0, -1)
                elif event.key == pygame.K_DOWN:
                    new_direction = (0, 1)
                elif event.key == pygame.K_LEFT:
                    new_direction = (-1, 0)
                elif event.key == pygame.K_RIGHT:
                    new_direction = (1, 0)

                # запрет разворота назад
                if (new_direction[0] != -previous_direction[0] or
                    new_direction[1] != -previous_direction[1]):
                    direction = new_direction

        # движение
        head = snake[0]
        new_head = (head[0] + direction[0], head[1] + direction[1])
        snake.insert(0, new_head)

        # еда / рост
        if snake[0] == food:
            score += 1
            food = generate_food(snake)
        else:
            snake.pop()

        previous_direction = direction

        # столкновение с собой
        if snake[0] in snake[1:]:
            result = game_over_screen()
            if result == "restart":
                running = False
                continue
            else:
                pygame.quit()
                sys.exit()

        # границы
        head = snake[0]
        if (
            head[0] < 0 or head[0] >= GRID_SIZE or
            head[1] < 0 or head[1] >= GRID_SIZE
        ):
            result = game_over_screen()
            if result == "restart":
                running = False
                continue
            else:
                pygame.quit()
                sys.exit()

        # отрисовка
        screen.fill((0, 0, 0))

        for x in range(GRID_SIZE):
            for y in range(GRID_SIZE):
                pygame.draw.rect(
                    screen,
                    (60, 60, 60),
                    (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                    1
                )

        fx = food[0] * CELL_SIZE
        fy = food[1] * CELL_SIZE
        pygame.draw.rect(screen, (255, 0, 0), (fx, fy, CELL_SIZE, CELL_SIZE))

        for segment in snake:
            x = segment[0] * CELL_SIZE
            y = segment[1] * CELL_SIZE
            pygame.draw.rect(screen, (0, 255, 0), (x, y, CELL_SIZE, CELL_SIZE))

        font = pygame.font.SysFont(None, 40)
        text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(text, (10, 10))

        pygame.display.update()
        clock.tick(FPS)