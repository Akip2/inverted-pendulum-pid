from pymunk import Body, Poly, Space, moment_for_box, PivotJoint, ShapeFilter
from config import ChariotConfig, PendulumConfig

class Pendulum:
    _body: Body
    
    def __init__(self, space: Space, chassis: Body):
        mass = PendulumConfig.mass
        size = PendulumConfig.size
        moment = moment_for_box(mass, size)

        self._body = Body(
            mass,
            moment
        )

        chassis_width, chassis_height = ChariotConfig.chassis_size
        self._body.position = (
            chassis.position.x,
            chassis.position.y + (chassis_height / 2) + (size[1] / 2),
        )

        shape = Poly.create_box(self._body, size)
        shape.filter = ShapeFilter(categories=0)

        joint_position = (self._body.position.x, self._body.position.y - (size[1] / 2))
        joint = PivotJoint(chassis, self._body, joint_position)

        self._body.angle = -0.5
        space.add(self._body, shape, joint)

    def get_error(self):
        return 0 - self._body.angle