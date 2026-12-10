import pymunk
from pymunk import Body, Space, Vec2d
from chariot import Chariot

class Sim:
    _space: Space
    _chariot: Chariot

    def __init__(self):
        self._space = pymunk.Space()
        self._chariot = Chariot(self._space)

    def update(self, dt: float):
        self._space.step(dt)

    def debug_draw(self, draw_options):
        self._space.debug_draw(
            draw_options
        )