"""Draws Flight Agent with Pygame.

The renderer only reads the game; it never changes it. All art is built
from the pixel grids in art.py and scaled up by a whole number, so pixels
stay sharp. Positions stay in game pixels until the moment something is
drawn, which keeps movement smooth even at a large scale.
"""

import math

import pygame

from flight_agent import art
from flight_agent.font import GLYPH_HEIGHT, text_pixels, text_width
from flight_agent.game import (
    CAPSTONE_HEIGHT,
    CAPSTONE_RAISE,
    GROUND_Y,
    HEIGHT,
    PILLAR_INSET,
    SCROLL_SPEED,
    WIDTH,
)

COLORS = {key: pygame.Color(value) for key, value in art.PALETTE.items()}
FAR_COLORS = {key: color.lerp(pygame.Color(art.HAZE), 0.45) for key, color in COLORS.items()}

BIRD_SPRITE_CENTER = (14, 9)  # where the hitbox centre sits inside the bird sprite
STONE_HEIGHT = len(art.STONE)
MOSS_STONE_OFFSET = 4  # the first stone under the moss cap starts this far below the gap

# Scenery, in game pixels. Every layer is one screen wide and repeats.
CLOUD_SPOTS = [(-6, 10), (40, 36), (92, 14), (148, 44), (196, 6)]
GLINT_SPOTS = [(30, 30), (128, 6), (178, 66), (226, 28)]
FAR_SUMMITS = [(20, 96), (68, 100), (116, 92), (164, 102), (212, 97)]
NEAR_SUMMITS = [(0, 118), (40, 114), (80, 121), (120, 116), (160, 123), (200, 113)]
PINE_OFFSETS = [2, 0, -3, 1, 2, 3, 0, 1, 3, 2, 2, 0]  # the treeline of the concept art
# Parallax: how fast each layer moves compared with the gates.
CLOUD_SPEED = 0.1
FAR_SPEED = 0.2
NEAR_SPEED = 0.4

TRAIL_EVERY = 6  # steps between two dots of the flight trail
TRAIL_LENGTH = 10
FLASH_FRAMES = 10  # how long the screen flashes after a crash
PANEL_DELAY = 18  # frames after a crash before the game over panel shows


def grid_to_surface(grid, colors=COLORS):
    """Turn a pixel grid from art.py into a 1x surface."""
    surface = pygame.Surface((len(grid[0]), len(grid)), pygame.SRCALPHA)
    for y, row in enumerate(grid):
        for x, key in enumerate(row):
            if key != ".":
                surface.set_at((x, y), colors[key])
    return surface


def blit_wrapped(layer, image, x, y):
    """Blit so the layer repeats seamlessly: what falls off one side comes back on the other."""
    for shift in (-WIDTH, 0, WIDTH):
        layer.blit(image, (x + shift, y))


def hill_top(x):
    step_x = x - x % 3  # the hills rise and fall in 3 pixel steps, like the concept art
    wave = 1.6 * math.sin(2 * math.pi * step_x / 80) + 1.2 * math.sin(2 * math.pi * step_x / 48 + 1.3)
    return GROUND_Y + 2 + round(wave)


def make_icon():
    """The window icon. Works before the window exists."""
    icon = pygame.Surface((22, 22), pygame.SRCALPHA)
    icon.blit(grid_to_surface(art.BIRD_GLIDE), (0, 3))
    return pygame.transform.scale(icon, (44, 44))


class Renderer:
    def __init__(self, scale):
        """Build every image once. Call this after the window is open."""
        self.scale = scale
        self.bird_flap = self._sprite(art.BIRD_FLAP)
        self.bird_glide = self._sprite(art.BIRD_GLIDE)
        self.glint = self._sprite(art.GLINT)
        self.stone = self._sprite(art.STONE)
        self.moss = self._sprite(art.MOSS)
        self.capstone = self._sprite(art.CAPSTONE)

        self.sky = self._scaled(self._build_sky())
        self.clouds = self._scaled(self._build_clouds())
        self.far_mountains = self._scaled(self._build_mountains(FAR_SUMMITS, FAR_COLORS))
        self.near_mountains = self._scaled(self._build_mountains(NEAR_SUMMITS, COLORS))
        self.ground = self._scaled(self._build_ground())

        screen_size = (WIDTH * scale, HEIGHT * scale)
        self.dim = pygame.Surface(screen_size, pygame.SRCALPHA)
        self.dim.fill((21, 41, 70, 120))
        self.flash = pygame.Surface(screen_size)
        self.flash.fill((255, 255, 255))

        self.trail = []  # [x, y] of each dot of the flight trail
        self.text_cache = {}

    # ----- building the images -----

    def _scaled(self, surface):
        size = (surface.get_width() * self.scale, surface.get_height() * self.scale)
        return pygame.transform.scale(surface, size).convert_alpha()

    def _sprite(self, grid):
        return self._scaled(grid_to_surface(grid))

    def _build_sky(self):
        sky = pygame.Surface((WIDTH, HEIGHT))
        for top, color in art.SKY_BANDS:
            sky.fill(pygame.Color(color), (0, top, WIDTH, HEIGHT - top))
        return sky

    def _build_clouds(self):
        layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        cloud = grid_to_surface(art.CLOUD)
        glint = grid_to_surface(art.GLINT)
        for x, y in CLOUD_SPOTS:
            blit_wrapped(layer, cloud, x, y)
        for x, y in GLINT_SPOTS:
            blit_wrapped(layer, glint, x, y)
        return layer

    def _build_mountains(self, spots, colors):
        layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        # A solid foot under the lowest peak, so no sky shows between the mountains.
        lowest_top = max(y for _, y in spots)
        layer.fill(colors["m"], (0, lowest_top + 20, WIDTH, HEIGHT))
        summit = grid_to_surface(art.SUMMIT, colors)
        for x, y in spots:
            blit_wrapped(layer, summit, x, y)
        return layer

    def _build_ground(self):
        layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        hill = pygame.Color(art.HILL)
        for x in range(WIDTH):
            top = hill_top(x)
            layer.fill(hill, (x, top, 1, HEIGHT - top))
        pine = grid_to_surface(art.PINE)
        for i, x in enumerate(range(0, WIDTH, 5)):
            back = PINE_OFFSETS[i % len(PINE_OFFSETS)]
            front = PINE_OFFSETS[(i + 5) % len(PINE_OFFSETS)]
            blit_wrapped(layer, pine, x - 1, GROUND_Y - 1 + back)
            blit_wrapped(layer, pine, x + 1, GROUND_Y + 5 + front)
        return layer

    # ----- drawing the world -----

    def _blit(self, screen, image, x, y):
        """Blit an image at a position in game pixels."""
        screen.blit(image, (round(x * self.scale), round(y * self.scale)))

    def _draw_layer(self, screen, layer, scroll, speed):
        x = -round((scroll * speed) % WIDTH * self.scale)
        screen.blit(layer, (x, 0))
        screen.blit(layer, (x + WIDTH * self.scale, 0))

    def draw_world(self, screen, game, scroll, bird_y, wing_down):
        """Draw the sky, the gates, the trees and the bird.

        scroll is how far the world has moved in total; bird_y lets the
        title screen bob the bird without touching the game.
        """
        screen.blit(self.sky, (0, 0))
        self._draw_layer(screen, self.clouds, scroll, CLOUD_SPEED)
        self._draw_layer(screen, self.far_mountains, scroll, FAR_SPEED)
        self._draw_layer(screen, self.near_mountains, scroll, NEAR_SPEED)
        for gate in game.gates:
            if gate.x < WIDTH:
                self._draw_gate(screen, gate)
        self._draw_layer(screen, self.ground, scroll, 1)
        self._draw_trail(screen)
        self._draw_bird(screen, game.bird, bird_y, wing_down)

    def _draw_gate(self, screen, gate):
        pillar_x = gate.x + PILLAR_INSET
        # Top pillar: stones stacked upwards from the gap, then the capstone.
        y = gate.gap_top - STONE_HEIGHT
        while y > -STONE_HEIGHT:
            self._blit(screen, self.stone, pillar_x, y)
            y -= STONE_HEIGHT
        self._blit(screen, self.capstone, gate.x, gate.gap_top - CAPSTONE_RAISE - CAPSTONE_HEIGHT)
        # Bottom pillar: stones down to the ground, then the moss cap on top.
        y = gate.gap_bottom + MOSS_STONE_OFFSET
        while y < GROUND_Y:
            self._blit(screen, self.stone, pillar_x, y)
            y += STONE_HEIGHT
        self._blit(screen, self.moss, gate.x, gate.gap_bottom)

    def _draw_bird(self, screen, bird, bird_y, wing_down):
        image = self.bird_flap if wing_down else self.bird_glide
        center_x, center_y = BIRD_SPRITE_CENTER
        self._blit(screen, image, bird.x - center_x, bird_y - center_y)
        # A small sparkle drifts away behind the bird after each flap.
        if bird.frames_since_flap < 8:
            self._blit(screen, self.glint, bird.x - 20 - bird.frames_since_flap, bird_y - 2)

    # ----- flight trail -----

    def update_trail(self, game):
        """Call once per step while playing: the dots move with the world."""
        for dot in self.trail:
            dot[0] -= SCROLL_SPEED
        if game.frame % TRAIL_EVERY == 0:
            self.trail.append([game.bird.x - 16, game.bird.y])
        self.trail = self.trail[-TRAIL_LENGTH:]

    def clear_trail(self):
        self.trail = []

    def _draw_trail(self, screen):
        size = 2 * self.scale
        shadow = pygame.Color(art.TRAIL_SHADOW)
        dot_color = pygame.Color(art.TRAIL_DOT)
        for x, y in self.trail:
            left = round(x * self.scale)
            top = round(y * self.scale)
            screen.fill(shadow, (left, top + self.scale, size, size))
            screen.fill(dot_color, (left, top, size, size))

    # ----- text and screens -----

    def _text_image(self, text, size, colors):
        """Text with a dark outline. size is how many game pixels one font pixel takes."""
        key = (text, size, colors)
        if key not in self.text_cache:
            surface = pygame.Surface((text_width(text) + 2, GLYPH_HEIGHT + 2), pygame.SRCALPHA)
            pixels = list(text_pixels(text))
            outline = pygame.Color(art.NAVY)
            for x, y in pixels:
                surface.fill(outline, (x, y, 3, 3))
            for x, y in pixels:
                surface.set_at((x + 1, y + 1), pygame.Color(colors[y]))
            factor = size * self.scale
            image_size = (surface.get_width() * factor, surface.get_height() * factor)
            self.text_cache[key] = pygame.transform.scale(surface, image_size).convert_alpha()
        return self.text_cache[key]

    def _draw_text(self, screen, text, top, size=1, colors=art.TEXT_COLORS):
        """Draw text centred across the screen, with its top at a row in game pixels."""
        image = self._text_image(text, size, colors)
        x = (WIDTH * self.scale - image.get_width()) // 2
        screen.blit(image, (x, top * self.scale))

    def _draw_panel(self, screen, x, y, width, height):
        s = self.scale
        pygame.draw.rect(screen, pygame.Color(art.NAVY), (x * s, y * s, width * s, height * s))
        inner = ((x + 1) * s, (y + 1) * s, (width - 2) * s, (height - 2) * s)
        pygame.draw.rect(screen, pygame.Color(art.PANEL_FILL), inner)
        top_line = ((x + 1) * s, (y + 1) * s, (width - 2) * s, s)
        pygame.draw.rect(screen, pygame.Color(art.PANEL_LIGHT), top_line)

    def draw_title(self, screen, frame, best):
        self._draw_text(screen, "FLIGHT AGENT", 22, size=2, colors=art.TITLE_COLORS)
        if frame % 60 < 42:  # blink
            self._draw_text(screen, "SPACE OR CLICK TO FLAP", 44)
        if best > 0:
            self._draw_text(screen, f"BEST {best}", 54)
        self._draw_text(screen, "ESC TO QUIT", HEIGHT - 9)

    def draw_score(self, screen, score):
        self._draw_text(screen, str(score), 8, size=3, colors=art.TITLE_COLORS)

    def draw_game_over(self, screen, score, best, new_best, frames_since_crash, can_restart):
        if frames_since_crash < FLASH_FRAMES:
            self.flash.set_alpha(round(200 * (1 - frames_since_crash / FLASH_FRAMES)))
            screen.blit(self.flash, (0, 0))
        if frames_since_crash < PANEL_DELAY:
            return
        screen.blit(self.dim, (0, 0))
        self._draw_panel(screen, 64, 36, 112, 82)
        self._draw_text(screen, "GAME OVER", 44, size=2, colors=art.TITLE_COLORS)
        self._draw_text(screen, f"SCORE {score}", 66)
        self._draw_text(screen, f"BEST {best}", 76)
        if new_best:
            self._draw_text(screen, "NEW BEST!", 86, colors=art.TITLE_COLORS)
        if can_restart and (frames_since_crash // 20) % 2 == 0:
            self._draw_text(screen, "SPACE TO RETRY", 98)
        self._draw_text(screen, "ESC TO QUIT", 108)
