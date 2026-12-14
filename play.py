"""Play Flight Agent in a window.

Run it from the project folder:

    .venv\\Scripts\\python.exe play.py
    .venv\\Scripts\\python.exe play.py --seed 7    (the same course every time)

Space, Up, W or a left click flaps. Esc or Q quits.
"""

import argparse
import math
import os

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")  # skip Pygame's hello message

import pygame

from flight_agent.game import BIRD_START_Y, HEIGHT, SCROLL_SPEED, WIDTH, FlightGame
from flight_agent.renderer import Renderer, make_icon

FPS = 60
RESTART_DELAY = 30  # frames after a crash before a press restarts, so a late flap does not skip the score
FLAP_KEYS = (pygame.K_SPACE, pygame.K_UP, pygame.K_w)
QUIT_KEYS = (pygame.K_ESCAPE, pygame.K_q)

READY = "ready"
PLAYING = "playing"
GAME_OVER = "game over"


def choose_scale():
    """The largest whole-number scale that fits on the screen, between 2 and 5."""
    info = pygame.display.Info()
    fits = min((info.current_w - 40) // WIDTH, (info.current_h - 120) // HEIGHT)
    return max(2, min(5, fits))


def main():
    parser = argparse.ArgumentParser(description="Play Flight Agent.")
    parser.add_argument("--seed", type=int, help="play the same course every time")
    args = parser.parse_args()

    pygame.init()
    scale = choose_scale()
    pygame.display.set_caption("Flight Agent")
    pygame.display.set_icon(make_icon())
    screen = pygame.display.set_mode((WIDTH * scale, HEIGHT * scale))
    clock = pygame.time.Clock()
    renderer = Renderer(scale)
    game = FlightGame(args.seed)

    mode = READY
    scroll = 0.0  # how far the scenery has moved
    frame = 0
    frames_since_crash = 0
    best = 0
    new_best = False
    running = True

    while running:
        flap = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key in QUIT_KEYS:
                running = False
            elif event.type == pygame.KEYDOWN and event.key in FLAP_KEYS:
                flap = True
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                flap = True

        # The first flap on the title screen starts the game and already counts as a flap.
        if mode == READY and flap:
            mode = PLAYING

        if mode == READY:
            scroll += SCROLL_SPEED
        elif mode == PLAYING:
            game.step(flap)
            scroll += SCROLL_SPEED
            renderer.update_trail(game)
            if game.done:
                mode = GAME_OVER
                frames_since_crash = 0
                new_best = game.score > best
                best = max(best, game.score)
        elif mode == GAME_OVER:
            frames_since_crash += 1
            if flap and frames_since_crash > RESTART_DELAY:
                game.reset(args.seed)
                renderer.clear_trail()
                mode = READY

        if mode == READY:
            bird_y = BIRD_START_Y + math.sin(frame / 9) * 2
            wing_down = (frame // 8) % 2 == 0
        else:
            bird_y = game.bird.y
            wing_down = game.bird.frames_since_flap < 6
        renderer.draw_world(screen, game, scroll, bird_y, wing_down)

        if mode == READY:
            renderer.draw_title(screen, frame, best)
        elif mode == PLAYING:
            renderer.draw_score(screen, game.score)
        else:
            can_restart = frames_since_crash > RESTART_DELAY
            renderer.draw_game_over(screen, game.score, best, new_best, frames_since_crash, can_restart)

        pygame.display.flip()
        clock.tick(FPS)
        frame += 1

    pygame.quit()


if __name__ == "__main__":
    main()
