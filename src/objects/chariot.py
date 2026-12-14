from pymunk import Body, Space, moment_for_box, Poly
from config import ChariotConfig, ScreenConfig
from objects.pendulum import Pendulum
from objects.wheel import Wheel

class Chariot:
    _chassis: Body

    _left_wheel: Wheel
    _right_wheel: Wheel
    _pendulum: Pendulum

    def __init__(self, space: Space):
        self._setup_chassis(space)
        self._left_wheel = Wheel(space, self._chassis, is_left=True)
        self._right_wheel = Wheel(space, self._chassis, is_left=False)
        self._pendulum = Pendulum(space, self._chassis)

    def _setup_chassis(self, space: Space):
        mass = ChariotConfig.chassis_mass
        size = ChariotConfig.chassis_size

        self._chassis = Body(
            mass,
            moment_for_box(mass, size)
        )
        self._chassis.position = (ScreenConfig.width / 2, 80)

        shape = Poly.create_box(self._chassis, size)

        space.add(self._chassis, shape)

    def update(self, dt: float):
        self._right_wheel.update(dt)
        self._left_wheel.update(dt)

    def get_error(self):
        return self._pendulum.get_error()

    def execute_command(self, command: float):
        velocity = -command * 100
        self._left_wheel.set_target_velocity(velocity)
        self._right_wheel.set_target_velocity(velocity)
