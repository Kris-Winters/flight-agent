import os

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

import pygame
import torch

import flight_agent.agent.state as state
from flight_agent.agent.nn import NN
from flight_agent.game import HEIGHT, SCROLL_SPEED, WIDTH, FlightGame
from flight_agent.renderer import Renderer, make_icon

FPS = 60
SCALE = 4
PAUSE_AFTER_CRASH = 60


def main():
    model = NN()
    model.load_state_dict(torch.load("flight_model.pt"))
    model.eval()

    pygame.init()
    pygame.display.set_caption("Flight Agent")
    pygame.display.set_icon(make_icon())
    screen = pygame.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE))
    clock = pygame.time.Clock()
    renderer = Renderer(SCALE)

    game = FlightGame()
    scroll = 0.0
    pause = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_q):
                running = False

        if game.done:
            pause += 1
            if pause > PAUSE_AFTER_CRASH:
                print(game.score)
                game.reset()
                renderer.clear_trail()
                pause = 0
        else:
            with torch.no_grad():
                input = torch.tensor(state.give_state(game.get_state()), dtype=torch.float32)
                flap = model(input).item() >= 0.5
            game.step(flap)
            scroll += SCROLL_SPEED
            renderer.update_trail(game)

        renderer.draw_world(screen, game, scroll, game.bird.y, game.bird.frames_since_flap < 6)
        renderer.draw_score(screen, game.score)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
