# simulation.py

import math
from rocket import Rocket # type: ignore
from atmosphere import Atmosphere # type: ignore
from gravity import Gravity # type: ignore
from stage import Stage # type: ignore

def forces(rocket, atmosphere):
    thrust_x = rocket.current_thrust() * math.cos(math.radians(rocket.angle))
    thrust_y = rocket.current_thrust() * math.sin(math.radians(rocket.angle))
    drag = atmosphere.drag_force(rocket)
    speed = math.sqrt(rocket.vx**2 + rocket.vy**2)
    if speed > 0:
        drag_x = -drag * (rocket.vx / speed)
        drag_y = -drag * (rocket.vy / speed)
    else:
        drag_x, drag_y = 0.0, 0.0
    gravity_force = rocket.total_mass * rocket.g0
    return thrust_x + drag_x, thrust_y + drag_y - gravity_force

def simulate(rocket, atmosphere, stage):
    gravity = Gravity()
    dt = 0.1
    history = []
    while rocket.alive:
        if rocket.fuel_mass <= 20_000 and rocket.stage_number == 1:
            rocket.stage_number = 2
            rocket.current_stage = rocket.stage_2
            rocket.dry_mass = rocket.current_stage.dry_mass
            rocket.fuel_mass = rocket.current_stage.fuel_mass
        fx, fy = forces(rocket, atmosphere)
        ax = fx / rocket.total_mass
        ay = fy / rocket.total_mass
        rocket.vx += ax * dt
        rocket.vy += ay * dt
        rocket.x += rocket.vx * dt
        rocket.y += rocket.vy * dt
        rocket.time += dt
        if rocket.y <= 0 and rocket.time > 0.5 and rocket.vy < 0:
            rocket.y = 0
            rocket.vy = 0
            rocket.alive = False
        gravity.update(rocket)
        fuel_burn = rocket.fuel_burn_rate() * dt
        rocket.fuel_mass = max(0, rocket.fuel_mass - fuel_burn)
        history.append((rocket.time, rocket.x, rocket.y, rocket.vx, rocket.vy, rocket.fuel_mass))
    return history

if __name__ == "__main__":
    rocket = Rocket()
    atmosphere = Atmosphere()
    print("Starting simulation...")
    history = simulate(rocket, atmosphere, Stage)
    print(f"Steps: {len(history)}")
    print(f"Max altitude: {max(h[2] for h in history):.0f} m")