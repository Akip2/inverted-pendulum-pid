import math

from pymunk import Body, Circle, PivotJoint, Space, moment_for_circle
from config import ChariotConfig

class Wheel:
    _body: Body
    _target_velocity: float
    
    def __init__(self, space: Space, chassis: Body, is_left: bool):
        self._target_velocity = 0
        
        mass = ChariotConfig.wheel_mass
        radius = ChariotConfig.wheel_radius
        moment = moment_for_circle(mass, 0, radius)

        self._body = Body(mass, moment)

        chassis_width, chassis_height = ChariotConfig.chassis_size
        wheel_x_offset = chassis_width / 2 - ChariotConfig.wheel_offset
        wheel_y = chassis.position.y - chassis_height / 2 - radius
       
        direction = -1 if is_left else 1
        self._body.position = (
            chassis.position.x + direction * wheel_x_offset,
            wheel_y,
        )

        shape = Circle(self._body, radius)
        shape.friction = ChariotConfig.wheel_friction

        joint = PivotJoint(chassis, self._body, self._body.position)
        space.add(self._body, shape, joint)

    def set_target_velocity(self, target_velocity: float):
        self._target_velocity = target_velocity

    def update(self, dt: float):
        diff = self._target_velocity - self._body.angular_velocity
        actual_acceleration = dt * ChariotConfig.wheel_acceleration_per_second

        if abs(diff) <= actual_acceleration:
            self._body.angular_velocity = self._target_velocity
        else:
            self._body.angular_velocity += math.copysign(actual_acceleration, diff)