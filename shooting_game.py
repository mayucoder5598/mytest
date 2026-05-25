"""Text-based shooting game for beginners."""

import os
import random
import sys
import time

WIDTH = 20
HEIGHT = 10
PLAYER_CHAR = "A"
TARGET_CHAR = "X"
BULLET_CHAR = "|"
EMPTY_CHAR = " "
FRAME_DELAY = 0.15

if os.name == "nt":
    import msvcrt
else:
    import select
    import termios
    import tty


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def get_input():
    if os.name == "nt":
        if msvcrt.kbhit():
            key = msvcrt.getch()
            try:
                return key.decode("utf-8").lower()
            except (AttributeError, UnicodeDecodeError):
                return None
        return None

    dr, _, _ = select.select([sys.stdin], [], [], 0)
    if dr:
        return sys.stdin.read(1).lower()
    return None


def render_grid(player_x, targets, bullets, score, lives, level):
    grid = [[EMPTY_CHAR for _ in range(WIDTH)] for _ in range(HEIGHT)]

    for tx, ty in targets:
        if 0 <= ty < HEIGHT:
            grid[ty][tx] = TARGET_CHAR

    for bx, by in bullets:
        if 0 <= by < HEIGHT:
            grid[by][bx] = BULLET_CHAR

    grid[HEIGHT - 1][player_x] = PLAYER_CHAR

    clear_screen()
    print("Text Shooting Game")
    print(f"Score: {score}   Lives: {lives}   Level: {level}")
    print("Use 'a'/'d' to move, 's' to shoot, 'q' to quit.")
    print("+" + "-" * WIDTH + "+")
    for row in grid:
        print("|" + "".join(row) + "|")
    print("+" + "-" * WIDTH + "+")


def spawn_targets(level):
    count = min(5 + level, 10)
    return [(random.randint(0, WIDTH - 1), random.randint(0, 2)) for _ in range(count)]


def setup_unix_input():
    if os.name != "nt" and sys.stdin.isatty():
        return termios.tcgetattr(sys.stdin)
    return None


def restore_unix_input(settings):
    if settings is not None:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)


def main():
    player_x = WIDTH // 2
    bullets = []
    targets = spawn_targets(1)
    score = 0
    lives = 3
    level = 1
    tick = 0
    unix_settings = setup_unix_input()

    if os.name != "nt" and unix_settings is not None:
        tty.setcbreak(sys.stdin.fileno())

    try:
        while True:
            start_time = time.time()
            command = get_input()

            if command == "q":
                break
            if command == "a":
                player_x = max(0, player_x - 1)
            elif command == "d":
                player_x = min(WIDTH - 1, player_x + 1)
            elif command == "s":
                bullets.append((player_x, HEIGHT - 2))

            new_bullets = []
            for bx, by in bullets:
                new_y = by - 1
                if new_y >= 0:
                    new_bullets.append((bx, new_y))
            bullets = new_bullets

            new_targets = []
            threshold = max(1, 20 - level * 2)
            for tx, ty in targets:
                if tick % threshold == 0:
                    ty += 1
                if ty >= HEIGHT - 1:
                    lives -= 1
                else:
                    new_targets.append((tx, ty))
            targets = new_targets

            hit_positions = {(bx, by) for bx, by in bullets}
            new_targets = []
            for tx, ty in targets:
                if (tx, ty) in hit_positions:
                    score += 10
                else:
                    new_targets.append((tx, ty))
            targets = new_targets

            bullets = [(bx, by) for bx, by in bullets if (bx, by) not in hit_positions]

            if not targets:
                level += 1
                targets = spawn_targets(level)
                bullets = []

            render_grid(player_x, targets, bullets, score, lives, level)

            if lives <= 0:
                print("Game over. You have been hit too many times.")
                print(f"Final score: {score}")
                break

            tick += 1
            elapsed = time.time() - start_time
            time.sleep(max(0, FRAME_DELAY - elapsed))
    finally:
        restore_unix_input(unix_settings)
        if os.name == "nt":
            clear_screen()
            print("Thanks for playing!")


if __name__ == "__main__":
    main()
