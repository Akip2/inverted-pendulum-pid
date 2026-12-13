from pymunk import Body, Space, moment_for_box, Poly
from config import ChariotConfig
from objects.pendulum import Pendulum
from objects.wheel import Wheel

class Chariot:
    _chassis: Body

    _left_wheel: Wheel
    _right_wheel: Wheel
    _pendulum: Pendulum

    def __init__(self, space: Space):
        self._space = space
        self._setup_chassis(space)
        self._setup_wheels(space)
        
        self._left_wheel.set_target_velocity(-20)
        self._right_wheel.set_target_velocity(-20)
        self._pendulum = Pendulum(space, self._chassis)

    def _setup_chassis(self, space: Space):
        mass = ChariotConfig.chassis_mass
        size = ChariotConfig.chassis_size

        self._chassis = Body(
            mass,
            moment_for_box(mass, size)
        )
        self._chassis.position = (175, 80)

        shape = Poly.create_box(self._chassis, size)

        space.add(self._chassis, shape)

    def _setup_wheels(self, space: Space):
        self._left_wheel = Wheel(space, self._chassis, is_left=True)
        self._right_wheel = Wheel(space, self._chassis, is_left=False)

    def update(self, dt: float):
        self._right_wheel.update(dt)
        self._left_wheel.update(dt)
