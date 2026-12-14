class PidController:
    _kp: float
    _ki: float
    _kd: float

    _last_error: float
    _cumulative_error: float

    def __init__(self):
        self._kp = 5.5
        self._ki = 0.025
        self._kd = 5

        self._cumulative_error = 0
        self._last_error = None

    def get_command(self, error: float):
        self._cumulative_error += error

        p = self._kp * error
        i = self._ki * self._cumulative_error
        d = self._kd * (error - self._last_error) if (self._last_error != None) else 0

        self._last_error = error

        return p + i + d