# atmosphere.py

import math

class Atmosphere:
    def __init__(self):
        pass
    def air_density(self, altitude):
        if altitude < 0:
            return 0.0
        elif altitude >= 80_000:
            return 0.0
        elif altitude < 80_000:
            return 1.225 * math.exp(-altitude/8500) # simple exponential model
    
    def drag_force(self, r):
        vt = math.sqrt(r.vx**2 + r.vy**2)
        drag = 0.5 * self.air_density(r.y) * vt**2 * r.drag_coeff * r.cross_section
        return drag