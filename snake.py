# Ahmed's Cartoon Snake Game
# Made with Python and Pygame

import pygame
import random

pygame.init()

# =========================
# SCREEN SETTINGS
# =========================

WIDTH = 480
HEIGHT = 740
CELL = 24

COLS = WIDTH // CELL
ROWS = 24
TOP = 65

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ahmed's Snake Game")

clock = pygame.time.Clock()

font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 58)
small_font = pygame.font.Font(None, 28)

# =========================
# COLORS
# =========================

DARK = (18, 35, 28)
GRASS = (43, 91, 58)
GRASS2 = (48, 101, 64)

GREEN = (65, 165, 70)
LIGHT_GREEN = (105, 210, 90)
YELLOW = (235, 205, 95)

RED = (235, 65, 65)
WHITE = (255, 255, 255)
BLACK = (15, 20, 15)

BLUE = (55, 115, 175)
BROWN = (105, 65, 35)

# =========================
# TOUCH BUTTONS
# =========================

buttons = {
    "LEFT": pygame.Rect(10, 650, 110, 70),
    "UP": pygame.Rect(130, 650, 110, 70),
    "DOWN": pygame.Rect(250, 650, 110, 70),
    "RIGHT": pygame.Rect(370, 650, 100, 70)
}

restart_button = pygame.Rect(340, 10, 130, 44)

directions = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0)
}

# =========================
# GAME FUNCTIONS
# =========================

def new_food():

    empty = []

    for x in range(COLS):
        for y in range(ROWS):

            if (x, y) not in snake:
                empty.append((x, y))

    if not empty:
        return None

    return random.choice(empty)


def reset_game():

    global snake
    global direction
    global next_direction
    global food
    global score
    global game_over
    global speed

    snake = [
        (10, 12),
        (9, 12),
        (8, 12)
    ]

    direction = (1, 0)
    next_direction = direction

    score = 0
    speed = 160
    game_over = False

    food = new_food()


def change_direction(name):

    global next_direction

    new_dir = directions[name]

    # Prevent reverse movement
    if new_dir != (-direction[0], -direction[1]):
        next_direction = new_dir


def move_snake():

    global direction
    global food
    global score
    global game_over
    global speed

    if game_over:
        return

    direction = next_direction

    x, y = snake[0]
    dx, dy = direction

    new_head = (
        x + dx,
        y + dy
    )

    # Check walls
    if not (
        0 <= new_head[0] < COLS
        and 0 <= new_head[1] < ROWS
    ):
        game_over = True
        return

    eating = new_head == food

    # Check body collision
    body = snake if eating else snake[:-1]

    if new_head in body:
        game_over = True
        return

    snake.insert(0, new_head)

    if eating:

        score += 10

        # Increase difficulty
        speed = max(65, 160 - score // 5)

        food = new_food()

        if food is None:
            game_over = True

    else:
        snake.pop()


# =========================
# DRAW BACKGROUND
# =========================

def draw_background():

    screen.fill(DARK)

    for x in range(COLS):
        for y in range(ROWS):

            color = GRASS if (x + y) % 2 == 0 else GRASS2

            pygame.draw.rect(
                screen,
                color,
                (
                    x * CELL,
                    TOP + y * CELL,
                    CELL,
                    CELL
                )
            )


# =========================
# DRAW FOOD
# =========================

def draw_food():

    if food is None:
        return

    x, y = food

    cx = x * CELL + CELL // 2
    cy = TOP + y * CELL + CELL // 2

    # Apple
    pygame.draw.circle(
        screen,
        RED,
        (cx, cy),
        10
    )

    # Apple shine
    pygame.draw.circle(
        screen,
        (255, 180, 180),
        (cx - 3, cy - 3),
        3
    )

    # Leaf
    pygame.draw.ellipse(
        screen,
        LIGHT_GREEN,
        (cx, cy - 15, 10, 6)
    )

    # Stem
    pygame.draw.line(
        screen,
        BROWN,
        (cx, cy - 8),
        (cx + 2, cy - 13),
        2
    )


# =========================
# DRAW CARTOON SNAKE
# =========================

def draw_snake():

    # Connect body parts
    for i in range(len(snake) - 1):

        x1, y1 = snake[i]
        x2, y2 = snake[i + 1]

        p1 = (
            x1 * CELL + CELL // 2,
            TOP + y1 * CELL + CELL // 2
        )

        p2 = (
            x2 * CELL + CELL // 2,
            TOP + y2 * CELL + CELL // 2
        )

        pygame.draw.line(
            screen,
            GREEN,
            p1,
            p2,
            20
        )

    # Draw body from tail to head
    for i in range(len(snake) - 1, -1, -1):

        x, y = snake[i]

        cx = x * CELL + CELL // 2
        cy = TOP + y * CELL + CELL // 2

        if i == 0:

            # Snake head
            pygame.draw.circle(
                screen,
                LIGHT_GREEN,
                (cx, cy),
                14
            )

            dx, dy = direction

            # Perpendicular direction
            px, py = -dy, dx

            # Eyes
            for side in [-1, 1]:

                ex = cx + dx * 5 + px * side * 7
                ey = cy + dy * 5 + py * side * 7

                # White eye
                pygame.draw.circle(
                    screen,
                    WHITE,
                    (ex, ey),
                    5
                )

                # Black pupil
                pygame.draw.circle(
                    screen,
                    BLACK,
                    (ex + dx, ey + dy),
                    2
                )

            # Nose
            nose_x = cx + dx * 11
            nose_y = cy + dy * 11

            pygame.draw.circle(
                screen,
                (35, 95, 45),
                (nose_x, nose_y),
                2
            )

            # Red tongue
            tongue_start = (
                cx + dx * 13,
                cy + dy * 13
            )

            tongue_end = (
                cx + dx * 21,
                cy + dy * 21
            )

            pygame.draw.line(
                screen,
                RED,
                tongue_start,
                tongue_end,
                2
            )

            # Forked tongue
            for side in [-1, 1]:

                fork = (
                    tongue_end[0] + dx * 4 + px * side * 4,
                    tongue_end[1] + dy * 4 + py * side * 4
                )

                pygame.draw.line(
                    screen,
                    RED,
                    tongue_end,
                    fork,
                    2
                )

        else:

            # Body
            pygame.draw.circle(
                screen,
                GREEN,
                (cx, cy),
                12
            )

            # Yellow patterns
            if i % 2 == 0:

                pygame.draw.circle(
                    screen,
                    YELLOW,
                    (cx, cy),
                    6
                )


# =========================
# DRAW BUTTONS
# =========================

def draw_buttons():

    for name, rect in buttons.items():

        pygame.draw.rect(
            screen,
            BLUE,
            rect,
            border_radius=15
        )

        label = small_font.render(
            name,
            True,
            WHITE
        )

        label_rect = label.get_rect(
            center=rect.center
        )

        screen.blit(label, label_rect)


# =========================
# DRAW INTERFACE
# =========================

def draw_game():

    draw_background()

    draw_food()
    draw_snake()

    # Score
    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(score_text, (15, 20))

    # Restart button
    pygame.draw.rect(
        screen,
        BLUE,
        restart_button,
        border_radius=12
    )

    text = small_font.render(
        "Restart",
        True,
        WHITE
    )

    screen.blit(text, (365, 22))

    draw_buttons()

    # Game over
    if game_over:

        overlay = pygame.Surface(
            (WIDTH, ROWS * CELL),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 175))

        screen.blit(overlay, (0, TOP))

        message = big_font.render(
            "GAME OVER!",
            True,
            RED
        )

        message_rect = message.get_rect(
            center=(WIDTH // 2, 300)
        )

        screen.blit(message, message_rect)

        score_message = font.render(
            f"Final Score: {score}",
            True,
            WHITE
        )

        score_rect = score_message.get_rect(
            center=(WIDTH // 2, 350)
        )

        screen.blit(score_message, score_rect)

        again = small_font.render(
            "Tap Restart to play again",
            True,
            WHITE
        )

        again_rect = again.get_rect(
            center=(WIDTH // 2, 395)
        )

        screen.blit(again, again_rect)

    pygame.display.flip()


# =========================
# TOUCH CONTROLS
# =========================

def handle_touch(pos):

    if restart_button.collidepoint(pos):
        reset_game()
        return True

    if not game_over:

        for name, rect in buttons.items():

            if rect.collidepoint(pos):
                change_direction(name)
                break

    return False


# =========================
# MAIN GAME LOOP
# =========================

reset_game()

running = True

last_move = pygame.time.get_ticks()

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Touch / mouse
        elif event.type == pygame.MOUSEBUTTONDOWN:

            if handle_touch(event.pos):
                last_move = pygame.time.get_ticks()

        # Android finger touch
        elif event.type == pygame.FINGERDOWN:

            pos = (
                int(event.x * WIDTH),
                int(event.y * HEIGHT)
            )

            if handle_touch(pos):
                last_move = pygame.time.get_ticks()

        # Keyboard support
        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                change_direction("UP")

            elif event.key == pygame.K_DOWN:
                change_direction("DOWN")

            elif event.key == pygame.K_LEFT:
                change_direction("LEFT")

            elif event.key == pygame.K_RIGHT:
                change_direction("RIGHT")

    now = pygame.time.get_ticks()

    if now - last_move >= speed:

        move_snake()
        last_move = now

    draw_game()

    clock.tick(60)

pygame.quit()
