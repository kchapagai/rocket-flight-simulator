# gravity.py

import math

class Gravity:
    def __init__(self):
        self.pitch_kick_time = 5.0
        self.pitch_kick_angle = 70.0

    def update(self, rocket):
        velocity_angle = math.degrees(math.atan2(rocket.vy, rocket.vx))
        if rocket.time < self.pitch_kick_time:
            rocket.angle = 90.0
        elif rocket.time < self.pitch_kick_time + 1.0:
            rocket.angle = self.pitch_kick_angle
        else:
            rocket.angle = velocity_angle