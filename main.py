import matplotlib.pyplot as plt

# Robot position
x = 4
y = 5

# Fixed obstacles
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

plt.title("2D Dynamic Obstacle Avoidance")
plt.xlim(0, 10)
plt.ylim(0, 10)
plt.xticks(range(11))
plt.yticks(range(11))
plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.grid(True)
plt.gca().set_aspect("equal")

# Draw robot
dot = plt.scatter(
    x, y,
    color="blue",
    s=100,
    label="Robot"
)

# Draw fixed obstacles
for i, (ox, oy) in enumerate(fixed_obstacles):
    plt.scatter(
        ox, oy,
        color="red",
        marker="s",
        s=200,
        label="Fixed obstacles" if i == 0 else None
    )

# Draw moving obstacle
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

    # Check fixed obstacles
    for ox, oy in fixed_obstacles:
        if nx == ox and ny == oy:
            return True

    # Check current moving obstacle position
    if nx == x2 and ny == y2:
        return True

    # Check predicted moving obstacle position
    if nx == next_x2 and ny == next_y2:
        return True

    return False


# Predict obstacle movement
def move_obstacle():
    global direction

    if y2 <= 0:
        direction = 1

    elif y2 >= 10:
        direction = -1

    return x2, y2 + direction


# Automatic robot movement
def auto_move():
    global x, y, x2, y2

    for i in range(30):

        # Boundary detection
        if x >= 10:
            print("Boundary reached!")
            break

        # Predict moving obstacle position
        next_x2, next_y2 = move_obstacle()

        # Try moving right
        if not check_collision(x + 1, y, next_x2, next_y2):
            x = x + 1

        # Try moving upwards
        elif y < 10 and not check_collision(x, y + 1, next_x2, next_y2):
            y = y + 1
            print("Avoiding obstacle: moving up")

        # Try moving downwards
        elif y > 0 and not check_collision(x, y - 1, next_x2, next_y2):
            y = y - 1
            print("Avoiding obstacle: moving down")

        else:
            print("No safe movement!")
            break

        # Update moving obstacle
        x2 = next_x2
        y2 = next_y2

        # Update robot and obstacle visually
        dot.set_offsets([x, y])
        obstacle2.set_offsets([x2, y2])

        fig.canvas.draw_idle()

        # Display coordinates
        print("Robot:", x, y)
        print("Moving obstacle:", x2, y2)

        plt.pause(0.5)


# Display initial environment
plt.pause(1)

# Start autonomous navigation
auto_move()

# Keep graph open
plt.show()