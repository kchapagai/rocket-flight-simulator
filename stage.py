# stage.py

class Stage:
    def __init__(self, dry_mass, fuel_mass, thrust, specific_impulse):
        self.dry_mass = dry_mass
        self.fuel_mass = fuel_mass
        self.thrust = thrust
        self.specific_impulse = specific_impulse


# properties
def total_mass(self):
    return self.dry_mass + self.fuel_mass


def has_fuel(self):
    return self.fuel_mass > 0


def fuel_burn_rate(self, g0=9.80665):
    return self.thrust / (self.specific_impulse * self.g0)


def thrust(self):
    return self.thrust if self.has_fuel else 0

stage = Stage(10_000, 90_000, 2_000_000, 300)


