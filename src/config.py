from dataclasses import dataclass

@dataclass
class ChariotConfig:
    chassis_mass: float = 15
    chassis_size: tuple = (100, 50)

    wheel_offset: float = 10
    wheel_mass: float = 2
    wheel_radius: float = 12
    wheel_friction: float = 1
    wheel_acceleration_per_second: float = 500

@dataclass
class PendulumConfig:
    mass: float = 10
    size: tuple = (10, 200)

@dataclass
class PhysicsConfig:
    gravity: tuple = (0, -981)
    floor_friction: float = 1

@dataclass
class ScreenConfig:
    width: int = 1000
    height: int = 500