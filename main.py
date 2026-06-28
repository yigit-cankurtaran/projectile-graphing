import math
import matplotlib.pyplot as plt


def input_float(prompt, default):
    user_input = input(f"{prompt} [{default}]: \n")
    return float(user_input) if user_input else default


height = input_float("launch height (in meters)?", 1.5)
length = input_float("launch length (in meters)?", 0.0)
angle = input_float("angle of launch (in degrees)?", 45.0)
speed = input_float("speed of launch (meters per second)?", 25.0)
mass = input_float("projectile mass (kg)?", 0.15)
drag = input_float("drag coefficient?", 0.01)

a_grav = -9.8
x = length
y = height
vx = math.cos(math.radians(angle)) * speed
vy = math.sin(math.radians(angle)) * speed
dt = 0.01  # timestep
t = 0

print(f"initial horizontal speed is {vx} and initial vertical speed is {vy}")
x_pos = []
y_pos = []
y_v = []
x_v = []
time = []
x_a = []
y_a = []
speeds = []
accelerations = []

while y > 0:
    current_speed = math.hypot(vx, vy)
    # quadratic drag formula
    ax = -(drag * current_speed * vx) / mass
    ay = a_grav - (drag * current_speed * vy) / mass

    x_pos.append(x)
    x_v.append(vx)
    y_pos.append(y)
    y_v.append(vy)
    time.append(t)
    x_a.append(ax)
    y_a.append(ay)
    speeds.append(current_speed)
    accelerations.append(math.hypot(ax, ay))

    x += vx * dt
    y += vy * dt
    vx += ax * dt
    vy += ay * dt
    t += dt

    print(
        f"current time is {t}, horizontal position is {x}, horizontal speed is {vx}, vertical position is {y}, vertical speed is {vy}, horizontal acceleration is {ax}, vertical acceleration is {ay}\n"
    )

plt.figure()
plt.plot(x_pos, y_pos, label="projectile path")
plt.xlabel("Horizontal Position (m)")
plt.ylabel("Vertical Position (m)")
plt.title("Projectile Trajectory")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, y_v, label="vertical velocity")
plt.xlabel("Time (s)")
plt.ylabel("Velocity(meters/second)")
plt.title("Vertical Velocity Change Over Time")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, x_v, label="horizontal velocity")
plt.xlabel("Time (s)")
plt.ylabel("Velocity (meters/second)")
plt.title("Horizontal Velocity Change Over Time")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, speeds, label="total speed")
plt.xlabel("Time (s)")
plt.ylabel("Speed (meters/second)")
plt.title("Total Speed Change Over Time")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, x_pos, label="horizontal position")
plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.title("Horizontal Position Change Over Time")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, y_pos, label="vertical position")
plt.xlabel("Time (s)")
plt.ylabel("Position(m)")
plt.title("Vertical Position Change Over Time")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, x_a, label="horizontal acceleration")
plt.xlabel("Time (s)")
plt.ylabel("Acceleration (m/s^2)")
plt.title("Horizontal Acceleration Over Time")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, y_a, label="vertical acceleration")
plt.xlabel("Time (s)")
plt.ylabel("Acceleration (m/s^2)")
plt.title("vertical Acceleration Over Time")
plt.legend()
plt.grid(True)
plt.show()

plt.figure()
plt.plot(time, accelerations, label="total acceleration")
plt.xlabel("Time (s)")
plt.ylabel("Acceleration (m/s^2)")
plt.title("Total Acceleration Over Time")
plt.legend()
plt.grid(True)
plt.show()
