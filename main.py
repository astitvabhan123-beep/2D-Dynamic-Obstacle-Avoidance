import matplotlib.pyplot as plt

# Robot position
x = 4
y = 5

# Multiple fixed obstacles
fixed_obstacles = [
    (8, 5),
    (7, 6),
    (9, 7),
    (3, 3),
    (5, 8)
]

# Moving obstacle
x2 = 6
y2 = 7

direction = -1

# Create environment
fig = plt.figure(figsize=(8, 8))

plt.xlim(0, 10)
plt.ylim(0, 10)
plt.xticks(range(11))
plt.yticks(range(11))
plt.grid(True)
plt.gca().set_aspect("equal")

# Robot
dot = plt.scatter(x, y, color="blue", label="Robot")

# Draw all fixed obstacles
for ox, oy in fixed_obstacles:
    plt.scatter(ox, oy, color="red", marker="s", s=200)

# Moving obstacle
obstacle2 = plt.scatter(
    x2, y2,
    color="orange",
    marker="s",
    s=200,
    label="Moving obstacle"
)

plt.legend(loc="upper left")

# Collision detection
def check_collision(nx, ny, next_x2, next_y2):

    # Check every fixed obstacle
    for ox, oy in fixed_obstacles:
        if nx == ox and ny == oy:
            return True

    # Current moving obstacle position
    if nx == x2 and ny == y2:
        return True

    # Predicted moving obstacle position
    if nx == next_x2 and ny == next_y2:
        return True

    return False

# Predict moving obstacle position
def move_obstacle():
    global direction

    if y2 <= 0:
        direction = 1

    elif y2 >= 10:
        direction = -1

    return x2, y2 + direction

# Automatic movement
def auto_move():
    global x, y, x2, y2

    for i in range(30):

        if x >= 10:
            print("Boundary reached!")
            break

        # Predict obstacle movement
        next_x2, next_y2 = move_obstacle()

        # Move right
        if not check_collision(
            x + 1, y, next_x2, next_y2
        ):
            x = x + 1

        # Move upwards
        elif y < 10 and not check_collision(
            x, y + 1, next_x2, next_y2
        ):
            y = y + 1
            print("Avoiding obstacle: moving up")

        # Move downwards
        elif y > 0 and not check_collision(
            x, y - 1, next_x2, next_y2
        ):
            y = y - 1
            print("Avoiding obstacle: moving down")

        else:
            print("No safe movement!")
            break

        # Update moving obstacle
        x2 = next_x2
        y2 = next_y2

        # Update graph
        dot.set_offsets([x, y])
        obstacle2.set_offsets([x2, y2])

        fig.canvas.draw_idle()

        print("Robot:", x, y)
        print("Moving obstacle:", x2, y2)

        plt.pause(0.5)

plt.pause(1)

auto_move()

plt.show()