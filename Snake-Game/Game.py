
game_code = r'''
"""
Simple Snake Game (single-file)
Requirements: pygame
Install: pip install pygame
Run: python snake_game.py

Controls:
- Arrow keys or WASD to move
- R to restart after game over
- Esc or close window to quit
"""

import pygame
import random
import sys

# --- Configuration ---
CELL_SIZE = 20
CELL_NUMBER = 30  # grid will be CELL_NUMBER x CELL_NUMBER
WIDTH = CELL_SIZE * CELL_NUMBER
HEIGHT = CELL_SIZE * CELL_NUMBER
FPS = 10  # initial frames per second (speed)
SPEED_INCREMENT_SCORE = 5  # increase speed every N points
MAX_FPS = 30

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 20, 60)
GREEN = (34, 139, 34)
DARK_GREEN = (0, 100, 0)
GRAY = (40, 40, 40)
YELLOW = (255, 215, 0)

pygame.init()
pygame.display.set_caption("Snake - Single File")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font_small = pygame.font.SysFont(None, 24)
font_big = pygame.font.SysFont(None, 48)


def draw_text(surface, text, pos, font, color=WHITE):
    img = font.render(text, True, color)
    surface.blit(img, pos)


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.body = [(CELL_NUMBER // 2, CELL_NUMBER // 2),
                     (CELL_NUMBER // 2 - 1, CELL_NUMBER // 2),
                     (CELL_NUMBER // 2 - 2, CELL_NUMBER // 2)]
        self.direction = (1, 0)  # moving right
        self.grow_flag = False

    def head(self):
        return self.body[0]

    def move(self):
        head_x, head_y = self.head()
        dir_x, dir_y = self.direction
        new_head = ((head_x + dir_x) % CELL_NUMBER, (head_y + dir_y) % CELL_NUMBER)
        # Insert new head
        self.body.insert(0, new_head)
        # Remove tail unless growing
        if self.grow_flag:
            self.grow_flag = False
        else:
            self.body.pop()

    def change_direction(self, new_dir):
        # prevent reversing directly
        cur_x, cur_y = self.direction
        new_x, new_y = new_dir
        if (cur_x + new_x, cur_y + new_y) == (0, 0):
            return
        self.direction = new_dir

    def grow(self):
        self.grow_flag = True

    def collides_with_self(self):
        return self.head() in self.body[1:]


class Food:
    def __init__(self, snake_body):
        self.position = (0, 0)
        self.reposition(snake_body)

    def reposition(self, snake_body):
        free_cells = [(x, y) for x in range(CELL_NUMBER) for y in range(CELL_NUMBER) if (x, y) not in snake_body]
        if not free_cells:
            self.position = None
        else:
            self.position = random.choice(free_cells)


def draw_grid(surface):
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(surface, GRAY, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(surface, GRAY, (0, y), (WIDTH, y))


def draw_snake(surface, snake):
    for i, (x, y) in enumerate(snake.body):
        rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        if i == 0:
            pygame.draw.rect(surface, YELLOW, rect)  # head
        else:
            pygame.draw.rect(surface, GREEN, rect)
            pygame.draw.rect(surface, DARK_GREEN, rect, 1)  # border


def draw_food(surface, food):
    if food.position is None:
        return
    x, y = food.position
    rect = pygame.Rect(x * CELL_SIZE + 2, y * CELL_SIZE + 2, CELL_SIZE - 4, CELL_SIZE - 4)
    pygame.draw.rect(surface, RED, rect)


def game_loop():
    snake = Snake()
    food = Food(snake.body)
    score = 0
    fps = FPS
    running = True
    game_over = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_w):
                    snake.change_direction((0, -1))
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    snake.change_direction((0, 1))
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    snake.change_direction((-1, 0))
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    snake.change_direction((1, 0))
                elif event.key == pygame.K_r and game_over:
                    # restart
                    snake.reset()
                    food.reposition(snake.body)
                    score = 0
                    fps = FPS
                    game_over = False
                elif event.key == pygame.K_ESCAPE:
                    running = False
                    break

        if not running:
            break

        if not game_over:
            snake.move()

            # Check food collision
            if food.position is not None and snake.head() == food.position:
                snake.grow()
                score += 1
                food.reposition(snake.body)
                # increase speed every few points
                if score % SPEED_INCREMENT_SCORE == 0 and fps < MAX_FPS:
                    fps += 1

            # Check self collision
            if snake.collides_with_self():
                game_over = True

        # Draw
        screen.fill(BLACK)
        draw_grid(screen)
        draw_snake(screen, snake)
        draw_food(screen, food)

        # HUD
        draw_text(screen, f"Score: {score}", (10, 10), font_small)
        draw_text(screen, "Controls: Arrows / WASD  |  R to restart", (10, HEIGHT - 30), font_small)

        if game_over:
            # overlay
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            draw_text(screen, "Game Over", (WIDTH // 2 - 100, HEIGHT // 2 - 40), font_big, RED)
            draw_text(screen, f"Final Score: {score}", (WIDTH // 2 - 110, HEIGHT // 2 + 10), font_small, WHITE)
            draw_text(screen, "Press R to Restart or Esc to Quit", (WIDTH // 2 - 160, HEIGHT // 2 + 40), font_small, WHITE)

        pygame.display.flip()
        clock.tick(fps)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    try:
        game_loop()
    except SystemExit:
        pass
    except Exception as e:
        pygame.quit()
        print("An error occurred:", e)
'''

# write file
path = "/mnt/data/snake_game.py"
with open(path, "w", encoding="utf-8") as f:
    f.write(game_code)

# show the file path and a short preview (first 20 lines)
print("Saved snake game to:", path)
print("\nPreview (first 20 lines):\n")
with open(path, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i >= 20:
            break
        print(line.rstrip())
