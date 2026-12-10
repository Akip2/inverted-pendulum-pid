import pymunk
from pymunk import Body, Space

class Chariot:
    _left_wheel: Body
    _right_wheel: Body

    def __init__(self, space: Space):
        self._setup_wheels(space)

    def _setup_wheels(self, space: Space):
        self._left_wheel = pymunk.Body(1, float("inf"))
        self._right_wheel = pymunk.Body(1, float("inf"))
        
        left_shape = pymunk.Circle(self._left_wheel, 5)
        right_shape = pymunk.Circle(self._right_wheel, 5)

        space.add(self._left_wheel, left_shape)
        space.add(self._right_wheel, right_shape)

