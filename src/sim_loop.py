from pygame.time import Clock
from sim import Sim
from sim_viewer import SimViewer

class SimLoop:
    _fps: float
    _clock: Clock

    def __init__(self, fps: float = 60):
        self._fps = fps
        self._clock = Clock()


    def run(self):
        sim = Sim()
        sim_viewer = SimViewer(sim)

        dt = 1.0 / self._fps

        while sim_viewer.is_running():
            sim_viewer.handle_events()

            sim.update(dt)
            sim_viewer.render()

            self._clock.tick(self._fps)