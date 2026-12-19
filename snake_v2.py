# Ahmed's Snake Adventure
# Version: 2.0.0
# Developer: Ahmed
# Python + Pygame

import pygame
import random

pygame.init()

# -------------------------
# Screen
# -------------------------

W, H = 480, 800
CELL = 24
COLS, ROWS = 20, 24
TOP = 90

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Ahmed's Snake v2.0.0")

clock = pygame.time.Clock()

font = pygame.font.Font(None, 34)
small = pygame.font.Font(None, 27)
big = pygame.font.Font(None, 58)

# -------------------------
# Colours
# -------------------------

WHITE = (255, 255, 255)
BLACK = (12, 18, 25)
GREEN = (50, 155, 65)
LIGHT_GREEN = (110, 225, 100)
YELLOW = (245, 210, 85)
RED = (245, 65, 65)
BLUE = (45, 110, 190)

# -------------------------
# Game levels
# -------------------------

LEVELS = [
    ("FOREST", 0, 180,
     (35, 95, 55), (43, 110, 65)),

    ("DESERT", 50, 145,
     (195, 150, 80), (215, 174, 98)),

    ("ICE WORLD", 120, 115,
     (90, 155, 195), (110, 185, 225)),

    ("VOLCANO", 200, 90,
     (100, 40, 38), (125, 55, 48)),

    ("SPACE", 300, 70,
     (18, 20, 52), (28, 30, 70))
]

# -------------------------
# Buttons
# -------------------------

play_btn = pygame.Rect(110, 420, 260, 65)
difficulty_btn = pygame.Rect(110, 505, 260, 65)

pause_btn = pygame.Rect(355, 12, 115, 48)

buttons = {
    "LEFT": pygame.Rect(15, 705, 105, 65),
    "UP": pygame.Rect(130, 705, 105, 65),
    "DOWN": pygame.Rect(245, 705, 105, 65),
    "RIGHT": pygame.Rect(360, 705, 105, 65)
}

DIRS = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0)
}

DIFFICULTIES = [
    ("EASY", 1.4),
    ("NORMAL", 1.0),
    ("HARD", 0.75)
]

difficulty_index = 1

# -------------------------
# Game state
# -------------------------

state = "menu"
high_score = 0
score = 0
level = 0
direction = (1, 0)
next_direction = direction

snake = []
food = None
last_move = 0

# -------------------------
# Text helpers
# -------------------------

def text(message, x, y, color=WHITE, style=None):
    f = style or font
    image = f.render(str(message), True, color)
    screen.blit(image, (x, y))


def center_text(message, y, color=WHITE, style=None):
    f = style or font
    image = f.render(str(message), True, color)

    rect = image.get_rect(
        center=(W // 2, y)
    )

    screen.blit(image, rect)


def button(rect, label, color=BLUE):
    pygame.draw.rect(
        screen, color, rect,
        border_radius=14
    )

    image = small.render(label, True, WHITE)

    screen.blit(
        image,
        image.get_rect(center=rect.center)
    )


# -------------------------
# Level system
# -------------------------

def current_level():
    result = 0

    for index, item in enumerate(LEVELS):
        if score >= item[1]:
            result = index

    return result


def movement_speed():
    base = LEVELS[level][2]
    multiplier = DIFFICULTIES[difficulty_index][1]

    return int(base * multiplier)


# -------------------------
# Food
# -------------------------

def make_food():
    empty = []

    for x in range(COLS):
        for y in range(ROWS):
            if (x, y) not in snake:
                empty.append((x, y))

    if not empty:
        return None

    return random.choice(empty)


# -------------------------
# New game
# -------------------------

def new_game():
    global snake, food, score
    global direction, next_direction
    global level, state, last_move

    snake = [
        (10, 12),
        (9, 12),
        (8, 12)
    ]

    direction = (1, 0)
    next_direction = direction

    score = 0
    level = 0

    food = make_food()

    state = "playing"
    last_move = pygame.time.get_ticks()


# -------------------------
# Change direction
# -------------------------

def change_direction(name):
    global next_direction

    new_dir = DIRS[name]

    opposite = (
        -direction[0],
        -direction[1]
    )

    if new_dir != opposite:
        next_direction = new_dir


# -------------------------
# Move snake
# -------------------------

def move_snake():
    global direction, food
    global score, level
    global state, high_score

    direction = next_direction

    x, y = snake[0]
    dx, dy = direction

    head = (x + dx, y + dy)

    # Wall collision
    if not (
        0 <= head[0] < COLS
        and 0 <= head[1] < ROWS
    ):
        state = "gameover"
        return

    eating = head == food

    body = snake if eating else snake[:-1]

    # Body collision
    if head in body:
        state = "gameover"
        return

    snake.insert(0, head)

    if eating:
        score += 10

        high_score = max(high_score, score)

        food = make_food()
        level = current_level()

        if food is None:
            state = "won"

    else:
        snake.pop()


# -------------------------
# Draw background
# -------------------------

def draw_background():
    name, required, speed, c1, c2 = LEVELS[level]

    screen.fill(BLACK)

    for x in range(COLS):
        for y in range(ROWS):

            color = c1 if (x + y) % 2 else c2

            rect = (
                x * CELL,
                TOP + y * CELL,
                CELL,
                CELL
            )

            pygame.draw.rect(screen, color, rect)

    # Decorative elements
    for x in range(2, COLS, 5):
        for y in range(2, ROWS, 5):

            cx = x * CELL + 12
            cy = TOP + y * CELL + 12

            if level == 0:
                pygame.draw.circle(
                    screen, (25, 125, 50),
                    (cx, cy), 5
                )

            elif level == 1:
                pygame.draw.circle(
                    screen, (235, 205, 125),
                    (cx, cy), 5
                )

            elif level == 2:
                pygame.draw.line(
                    screen, WHITE,
                    (cx - 5, cy),
                    (cx + 5, cy), 2
                )
                pygame.draw.line(
                    screen, WHITE,
                    (cx, cy - 5),
                    (cx, cy + 5), 2
                )

            elif level == 3:
                pygame.draw.circle(
                    screen, (245, 90, 25),
                    (cx, cy), 5
                )

            elif level == 4:
                pygame.draw.circle(
                    screen, WHITE,
                    (cx, cy), 2
                )


# -------------------------
# Draw food
# -------------------------

def draw_food():
    if food is None:
        return

    x, y = food

    cx = x * CELL + 12
    cy = TOP + y * CELL + 12

    pygame.draw.circle(
        screen, RED, (cx, cy), 10
    )

    pygame.draw.circle(
        screen, (255, 190, 190),
        (cx - 3, cy - 3), 3
    )

    pygame.draw.ellipse(
        screen,
        LIGHT_GREEN,
        (cx, cy - 15, 10, 6)
    )


# -------------------------
# Cartoon snake
# -------------------------

def draw_snake():

    # Connect body
    for i in range(len(snake) - 1):

        x1, y1 = snake[i]
        x2, y2 = snake[i + 1]

        p1 = (
            x1 * CELL + 12,
            TOP + y1 * CELL + 12
        )

        p2 = (
            x2 * CELL + 12,
            TOP + y2 * CELL + 12
        )

        pygame.draw.line(
            screen, GREEN, p1, p2, 20
        )

    # Body and head
    for i in range(len(snake) - 1, -1, -1):

        x, y = snake[i]

        cx = x * CELL + 12
        cy = TOP + y * CELL + 12

        if i == 0:

            pygame.draw.circle(
                screen,
                LIGHT_GREEN,
                (cx, cy), 14
            )

            dx, dy = direction
            px, py = -dy, dx

            # Eyes
            for side in (-1, 1):

                ex = cx + dx * 5 + px * side * 7
                ey = cy + dy * 5 + py * side * 7

                pygame.draw.circle(
                    screen, WHITE,
                    (ex, ey), 5
                )

                pygame.draw.circle(
                    screen, BLACK,
                    (ex + dx, ey + dy), 2
                )

            # Tongue
            start = (
                cx + dx * 13,
                cy + dy * 13
            )

            end = (
                cx + dx * 21,
                cy + dy * 21
            )

            pygame.draw.line(
                screen, RED,
                start, end, 2
            )

            for side in (-1, 1):
                fork = (
                    end[0] + dx * 4 + px * side * 4,
                    end[1] + dy * 4 + py * side * 4
                )

                pygame.draw.line(
                    screen, RED,
                    end, fork, 2
                )

        else:

            pygame.draw.circle(
                screen, GREEN,
                (cx, cy), 12
            )

            if i % 2 == 0:
                pygame.draw.circle(
                    screen, YELLOW,
                    (cx, cy), 6
                )


# -------------------------
# Main menu
# -------------------------

def draw_menu():
    screen.fill((18, 36, 42))

    center_text(
        "AHMED'S",
        145, LIGHT_GREEN, big
    )

    center_text(
        "SNAKE ADVENTURE",
        210, YELLOW, font
    )

    center_text(
        "VERSION 2.0.0",
        270, WHITE, small
    )

    # Decorative snake
    for i in range(5):
        pygame.draw.circle(
            screen,
            GREEN,
            (190 + i * 24, 340),
            12
        )
    pygame.draw.circle(
        screen, LIGHT_GREEN,
        (310, 340), 17
    )

    pygame.draw.circle(
        screen, WHITE,
        (316, 333), 5
    )

    pygame.draw.circle(
        screen, BLACK,
        (318, 333), 2
    )

    button(play_btn, "PLAY GAME", GREEN)

    difficulty = DIFFICULTIES[difficulty_index][0]

    button(
        difficulty_btn,
        "DIFFICULTY: " + difficulty
    )

    center_text(
        "BEST SCORE: " + str(high_score),
        635, YELLOW
    )

    center_text(
        "Developed by Ahmed",
        740, WHITE, small
    )

    pygame.display.flip()


# -------------------------
# Game interface
# -------------------------

def draw_game():
    draw_background()
    draw_food()
    draw_snake()

    text("Score: " + str(score), 10, 8)

    text(
        "Level " + str(level + 1),
        10, 42, YELLOW, small
    )

    text(
        LEVELS[level][0],
        110, 44, WHITE, small
    )

    button(pause_btn, "PAUSE")

    for name, rect in buttons.items():
        button(rect, name)

    pygame.display.flip()


# -------------------------
# Full screen message
# -------------------------

def draw_overlay(title, subtitle):
    overlay = pygame.Surface(
        (W, H), pygame.SRCALPHA
    )

    overlay.fill((0, 0, 0, 185))
    screen.blit(overlay, (0, 0))

    center_text(title, 310, YELLOW, big)
    center_text(subtitle, 370)

    center_text(
        "Tap to return to menu",
        440, WHITE, small
    )

    pygame.display.flip()


# -------------------------
# Touch controls
# -------------------------

def handle_touch(pos):
    global state, difficulty_index
    global last_move

    if state == "menu":

        if play_btn.collidepoint(pos):
            new_game()

        elif difficulty_btn.collidepoint(pos):
            difficulty_index = (
                difficulty_index + 1
            ) % len(DIFFICULTIES)

        return

    if state == "playing":

        if pause_btn.collidepoint(pos):
            state = "paused"
            return

        for name, rect in buttons.items():
            if rect.collidepoint(pos):
                change_direction(name)
                return

    elif state == "paused":
        state = "playing"
        last_move = pygame.time.get_ticks()

    elif state in ("gameover", "won"):
        state = "menu"


# -------------------------
# Main loop
# -------------------------

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            handle_touch(event.pos)

        elif event.type == pygame.FINGERDOWN:

            pos = (
                int(event.x * W),
                int(event.y * H)
            )

            handle_touch(pos)

        elif event.type == pygame.KEYDOWN:

            keys = {
                pygame.K_UP: "UP",
                pygame.K_DOWN: "DOWN",
                pygame.K_LEFT: "LEFT",
                pygame.K_RIGHT: "RIGHT"
            }

            if state == "playing":

                if event.key in keys:
                    change_direction(
                        keys[event.key]
                    )

                elif event.key == pygame.K_SPACE:
                    state = "paused"

            elif state == "paused":
                if event.key == pygame.K_SPACE:
                    state = "playing"
                    last_move = pygame.time.get_ticks()

    now = pygame.time.get_ticks()

    if state == "playing":

        if now - last_move >= movement_speed():
            move_snake()
            last_move = now

    if state == "menu":
        draw_menu()

    else:
        draw_game()

        if state == "paused":
            draw_overlay(
                "PAUSED",
                "Game is paused"
            )

        elif state == "gameover":
            draw_overlay(
                "GAME OVER",
                "Final Score: " + str(score)
            )

        elif state == "won":
            draw_overlay(
                "YOU WIN!",
                "Final Score: " + str(score)
            )

    clock.tick(60)

pygame.quit()