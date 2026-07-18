import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import random

# Game settings
WINDOW_SIZE = 600
CELL_SIZE = 20
GRID_WIDTH = WINDOW_SIZE // CELL_SIZE
FPS = 10

# Colors
SNAKE_COLOR = (0.2, 0.6, 0.2)
FOOD_COLOR = (1.0, 0.0, 0.0)

# Direction vectors
DIRECTIONS = {
    "UP": (0, 1),
    "DOWN": (0, -1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0)
}

def draw_cell(x, y, color):
    glColor3f(*color)
    glBegin(GL_QUADS)
    glVertex2f(x * CELL_SIZE, y * CELL_SIZE)
    glVertex2f((x + 1) * CELL_SIZE, y * CELL_SIZE)
    glVertex2f((x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE)
    glVertex2f(x * CELL_SIZE, (y + 1) * CELL_SIZE)
    glEnd()

def random_food_position(snake):
    while True:
        x = random.randint(0, GRID_WIDTH - 1)
        y = random.randint(0, GRID_WIDTH - 1)
        if (x, y) not in snake:
            return x, y

def main():
    pygame.init()
    pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("OpenGL Snake Game")

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, WINDOW_SIZE, 0, WINDOW_SIZE)
    glMatrixMode(GL_MODELVIEW)

    clock = pygame.time.Clock()

    snake = [(10, 10)]
    direction = "RIGHT"
    food = random_food_position(snake)
    score = 0

    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False

            elif event.type == KEYDOWN:
                if event.key == K_UP and direction != "DOWN":
                    direction = "UP"
                elif event.key == K_DOWN and direction != "UP":
                    direction = "DOWN"
                elif event.key == K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                elif event.key == K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

        # Move snake
        dx, dy = DIRECTIONS[direction]
        head_x, head_y = snake[0]
        new_head = (head_x + dx, head_y + dy)

        # Check collision
        if (new_head in snake or
            new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
            new_head[1] < 0 or new_head[1] >= GRID_WIDTH):
            print(f"Game Over! Final Score: {score}")
            pygame.quit()
            return

        snake.insert(0, new_head)

        if new_head == food:
            score += 10
            food = random_food_position(snake)
        else:
            snake.pop()

        # Drawing
        glClear(GL_COLOR_BUFFER_BIT)
        glLoadIdentity()

        for segment in snake:
            draw_cell(segment[0], segment[1], SNAKE_COLOR)

        draw_cell(food[0], food[1], FOOD_COLOR)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
