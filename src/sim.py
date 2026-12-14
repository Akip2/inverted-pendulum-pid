from pymunk import Space, Segment
from controller.pid_controller import PidController
from objects.chariot import Chariot
from config import PhysicsConfig, ScreenConfig

class Sim:
    _space: Space
    _chariot: Chariot
    _controller: PidController

    def __init__(self):
        self._space = Space()
        self._space.gravity = PhysicsConfig.gravity

        self._chariot = Chariot(self._space)

        self._controller = PidController()

        floor = Segment(self._space.static_body, (0, 20), (ScreenConfig.width, 20), 2)
        floor.friction = PhysicsConfig.floor_friction

        self._space.add(floor)

    def update(self, dt: float):
        error = self._chariot.get_error()
        command = self._controller.get_command(error)
        self._chariot.execute_command(command)

        self._chariot.update(dt)
        self._space.step(dt)

    def debug_draw(self, draw_options):
        self._space.debug_draw(
            draw_options
        )