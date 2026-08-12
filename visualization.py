# visualization.py 

import math

from rocket import Rocket # type: ignore
from atmosphere import Atmosphere # type: ignore
from simulation import simulate # type: ignore
from stage import Stage # type: ignore
import matplotlib.pyplot as plt # type: ignore

rocket = Rocket()
atmosphere = Atmosphere()

history = simulate(rocket, atmosphere, Stage)
print(f"History length: {len(history)}")
print(f"First entry: {history[0]}")
print(f"Last entry: {history[-1]}")
times, xs, ys, vxs, vys, fuels = zip(*history)

plt.figure()

plt.subplot(3, 1, 1)
plt.plot(times, ys)
plt.title("Altitude vs Time")
plt.xlabel("Time (s)")
plt.ylabel("Altitude (m)")

plt.subplot(3, 1, 2)
speed = [math.sqrt(vx**2 + vy**2) for vx, vy in zip(vxs, vys)]
plt.plot(times, speed)
plt.title("Speed vs Time")
plt.xlabel("Time (s)")
plt.ylabel("Speed (m/s)")

plt.subplot(3, 1, 3)
plt.plot(xs, ys)
plt.title("Trajectory") 
plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Altitude (m)")

plt.tight_layout()
plt.savefig(r"C:\Users\kusha\Downloads\Rocket Sim\staged_launch.png")
plt.show()