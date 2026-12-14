"""The rules of Flight Agent, without any drawing.

This module does not use Pygame, so the game can run without a window and
as fast as the computer allows. Create a FlightGame, call step() once per
frame and read the state:

    game = FlightGame(seed=7)
    while not game.done:
        game.step(flap=False)
    print(game.score, game.get_state())

The same seed always gives the same course, and the same flaps on the same
course always give the same result.

Units: positions are in game pixels (the window shows them scaled up) and
speeds are in game pixels per step. The window runs 60 steps a second.
"""

import random
from dataclasses import dataclass

# The world, in game pixels. y grows downwards, like on the screen.
WIDTH = 240
HEIGHT = 160
GROUND_Y = 146  # the treeline: the bird crashes when it reaches it

# The bird. Its x never changes; the gates move towards it instead.
BIRD_X = 60
BIRD_START_Y = 72
BIRD_WIDTH = 12  # the hitbox is a bit smaller than the sprite, so near misses feel fair
BIRD_HEIGHT = 9
GRAVITY = 0.24  # added to the falling speed every step while the bird glides
FLAP_VELOCITY = -3.6  # a flap sets the speed to this; negative means up
MAX_FALL_SPEED = 4.0

# The gates: a stone pillar from the top and one from the ground, with a gap between.
SCROLL_SPEED = 1.2  # how far the gates move left every step
GATE_WIDTH = 16  # width of the capstone and the moss cap
PILLAR_INSET = 2  # the stone pillar is 2 pixels narrower than the caps on each side
PILLAR_WIDTH = GATE_WIDTH - 2 * PILLAR_INSET
CAPSTONE_HEIGHT = 5
CAPSTONE_RAISE = 3  # the capstone sits this far above the bottom of the top pillar
MOSS_CAP_HEIGHT = 6
GAP_SIZE = 50
GATE_SPACING = 96  # distance from one gate to the next
FIRST_GATE_X = WIDTH + 24
MIN_GAP_TOP = 18
MAX_GAP_TOP = GROUND_Y - 16 - GAP_SIZE
MAX_GAP_SHIFT = 40  # the next gap is at most this much higher or lower, so it can always be reached


@dataclass
class Box:
    """A rectangle used for collisions."""

    left: float
    top: float
    width: float
    height: float

    @property
    def right(self):
        return self.left + self.width

    @property
    def bottom(self):
        return self.top + self.height

    def overlaps(self, other):
        return (
            self.left < other.right
            and other.left < self.right
            and self.top < other.bottom
            and other.top < self.bottom
        )


@dataclass
class Bird:
    x: float
    y: float  # the centre of the hitbox
    velocity: float = 0.0
    frames_since_flap: int = 99  # a large number means "no recent flap"

    def update(self, flap):
        if flap:
            self.velocity = FLAP_VELOCITY
            self.frames_since_flap = 0
        else:
            self.velocity = min(self.velocity + GRAVITY, MAX_FALL_SPEED)
            self.frames_since_flap += 1
        self.y += self.velocity

    def box(self):
        return Box(self.x - BIRD_WIDTH / 2, self.y - BIRD_HEIGHT / 2, BIRD_WIDTH, BIRD_HEIGHT)


@dataclass
class Gate:
    x: float  # left edge of the caps
    gap_top: int
    scored: bool = False

    @property
    def gap_bottom(self):
        return self.gap_top + GAP_SIZE

    def boxes(self):
        """The solid parts: top pillar, its capstone, the moss cap and the bottom pillar."""
        pillar_x = self.x + PILLAR_INSET
        capstone_top = self.gap_top - CAPSTONE_RAISE - CAPSTONE_HEIGHT
        return [
            Box(pillar_x, 0, PILLAR_WIDTH, self.gap_top),
            Box(self.x, capstone_top, GATE_WIDTH, CAPSTONE_HEIGHT),
            Box(self.x, self.gap_bottom, GATE_WIDTH, MOSS_CAP_HEIGHT),
            Box(pillar_x, self.gap_bottom, PILLAR_WIDTH, GROUND_Y - self.gap_bottom),
        ]


class FlightGame:
    def __init__(self, seed=None):
        self.reset(seed)

    def reset(self, seed=None):
        """Start a new flight. Without a seed, a random course is picked."""
        if seed is None:
            seed = random.randrange(2**32)
        self.seed = seed
        self.rng = random.Random(seed)
        self.bird = Bird(BIRD_X, BIRD_START_Y)
        self.gates = []
        self.score = 0
        self.done = False
        self.frame = 0
        self._add_gates()

    def step(self, flap):
        """Advance the game by one frame. flap=True flaps, flap=False glides."""
        if self.done:
            return
        self.frame += 1
        self.bird.update(flap)
        for gate in self.gates:
            gate.x -= SCROLL_SPEED
        self._remove_passed_gates()
        self._add_gates()
        self.done = self._crashed()
        if not self.done:
            self._update_score()

    def next_gate(self):
        """The first gate the bird has not passed yet."""
        return next(gate for gate in self.gates if not gate.scored)

    def get_state(self):
        """The numbers that describe this moment of the game."""
        gate = self.next_gate()
        return {
            "bird_y": self.bird.y,
            "bird_velocity": self.bird.velocity,
            "gate_distance": gate.x - self.bird.x,
            "gap_top": gate.gap_top,
            "gap_bottom": gate.gap_bottom,
            "score": self.score,
            "done": self.done,
            "frame": self.frame,
        }

    def _add_gates(self):
        # Keep gates ready up to one spacing past the right edge of the screen,
        # so the next gate is always known, even before it is visible.
        while not self.gates or self.gates[-1].x < WIDTH + GATE_SPACING:
            if self.gates:
                last = self.gates[-1]
                x = last.x + GATE_SPACING
                lowest = max(MIN_GAP_TOP, last.gap_top - MAX_GAP_SHIFT)
                highest = min(MAX_GAP_TOP, last.gap_top + MAX_GAP_SHIFT)
            else:
                x = FIRST_GATE_X
                lowest, highest = MIN_GAP_TOP, MAX_GAP_TOP
            self.gates.append(Gate(x, self.rng.randint(lowest, highest)))

    def _remove_passed_gates(self):
        self.gates = [gate for gate in self.gates if gate.x + GATE_WIDTH > 0]

    def _crashed(self):
        bird = self.bird.box()
        if bird.top <= 0 or bird.bottom >= GROUND_Y:
            return True
        return any(bird.overlaps(part) for gate in self.gates for part in gate.boxes())

    def _update_score(self):
        bird_left = self.bird.box().left
        for gate in self.gates:
            if not gate.scored and gate.x + GATE_WIDTH < bird_left:
                gate.scored = True
                self.score += 1
