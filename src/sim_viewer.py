import pygame
from pygame.font import Font
from pygame.time import Clock
import pymunk
import pymunk.pygame_util

from sim import Sim

WIDTH = 600
HEIGHT = 600

class SimViewer:
    _sim: Sim
    _running: bool
    
    def __init__(self, sim: Sim):
        self._sim = sim
        self._running = True

        pygame.init()

        self._screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )

        pygame.display.set_caption("Inverted pendulum")
        pymunk.pygame_util.positive_y_is_up = True

        self._draw_options = pymunk.pygame_util.DrawOptions(
            self._screen
        )

        self._setup_colors()
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._stop()

            elif event.type == pygame.KEYDOWN:
                print("events")

    def _setup_colors(self):
        self._wheel_color = pygame.Color("green")
        self._background_color = pygame.Color("black")

    def render(self):
        self._screen.fill(self._background_color)

        self._apply_colors()

        self._sim.debug_draw(self._draw_options)

        pygame.display.flip()        

    def _apply_colors(self):
        for shape in self._sim._space.shapes:
            if shape.collision_type == 1:
                shape.color = self._wheel_color

    def _stop(self):
        self._running = False
        pygame.quit()

    def is_running(self):
        return self._running