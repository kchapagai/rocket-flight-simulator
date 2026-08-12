# rocket.py

class Rocket:
    def __init__(self):
        # --- Mass (kg) ---
        self.dry_mass = 10_000       # rocket structure, no fuel
        self.fuel_mass = 90_000      # starting fuel
        
        # --- Engine ---
        self.thrust = 2_000_000      # Newtons (constant for now)
        self.specific_impulse = 300  # Isp in seconds (fuel efficiency)
        self.g0 = 9.80665            # standard gravity (m/s²)
        
        # --- Geometry ---
        self.drag_coeff = 0.5        # Cd (dimensionless)
        self.cross_section = 10.0    # frontal area in m²
        
        # --- State ---
        self.x = 0.0        # horizontal position (m)
        self.y = 0.0        # vertical position (m)
        self.vx = 0.0       # horizontal velocity (m/s)
        self.vy = 0.0       # vertical velocity (m/s)
        self.angle = 90.0  # launch angle in degrees (90 = straight up)
        self.time = 0.0     # elapsed time (s)
        self.alive = True   # has it hit the ground?

        from stage import Stage

        self.stage_1 = Stage(10_000, 90_000, 2_000_000, 300)
        self.stage_2 = Stage(2_000, 20_000, 500_000, 350)
        self.current_stage = self.stage_1
        self.stage_number = 1
        
    @property
    def total_mass(self):
        return self.dry_mass + self.fuel_mass

    @property
    def has_fuel(self):
        return self.fuel_mass > 0

    def fuel_burn_rate(self):
        """kg/s of fuel burned based on thrust and Isp"""
        return self.thrust / (self.specific_impulse * self.g0)

    def current_thrust(self):
        """Returns actual thrust (0 if out of fuel)"""
        return self.thrust if self.has_fuel else 0.0
    
    def getrocket(self):
        return self
    
rocket = Rocket()


def main():
    rocket = Rocket()
    rocket.getrocket()

# 3. Use the name guard to execute the main function
if __name__ == "__main__":
    main()

