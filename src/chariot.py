from pymunk import Body, Space, PivotJoint, moment_for_box, Poly, moment_for_circle, Circle
from config import ChariotConfig

class Chariot:
    _left_wheel: Body
    _right_wheel: Body
    _chassis: Body

    def __init__(self, space: Space):
        self._space = space
        self._setup_chassis(space)
        self._setup_wheels(space)
        self._setup_constraints(space)

    def _setup_chassis(self, space: Space):
        mass = ChariotConfig.chassis_mass
        size = ChariotConfig.chassis_size

        self._chassis = Body(
            mass,
            moment_for_box(mass, size)
        )
        self._chassis.position = (175, 70)

        shape = Poly.create_box(self._chassis, size)
        shape.friction = 0.8

        space.add(self._chassis, shape)

    def _setup_wheels(self, space: Space):
        mass = ChariotConfig.wheel_mass
        radius = ChariotConfig.wheel_radius
        moment = moment_for_circle(mass, 0, radius)

        self._left_wheel = Body(mass, moment)
        self._right_wheel = Body(mass, moment)

        chassis_x = self._chassis.position.x
        chassis_y = self._chassis.position.y
        chassis_width, chassis_height = ChariotConfig.chassis_size

        wheel_x_offset = chassis_width / 2 - ChariotConfig.wheel_offset
        wheel_y = chassis_y - chassis_height / 2 - radius
        self._left_wheel.position = (chassis_x - wheel_x_offset, wheel_y)
        self._right_wheel.position = (chassis_x + wheel_x_offset, wheel_y)

        left_shape = Circle(self._left_wheel, radius)
        right_shape = Circle(self._right_wheel, radius)

        left_shape.friction = ChariotConfig.wheel_friction
        right_shape.friction = ChariotConfig.wheel_friction

        space.add(
            self._left_wheel, left_shape,
            self._right_wheel, right_shape
        )

    def _setup_constraints(self, space: Space):
        left_joint = PivotJoint(
            self._chassis,
            self._left_wheel,
            self._left_wheel.position
        )

        right_joint = PivotJoint(
            self._chassis,
            self._right_wheel,
            self._right_wheel.position
        )

        space.add(left_joint, right_joint)

    def move(self):
        self._right_wheel.angular_velocity = -5
        self._left_wheel.angular_velocity = -5
