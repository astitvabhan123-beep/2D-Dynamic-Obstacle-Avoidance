# 2D Dynamic Obstacle Avoidance

## Overview

A Python-based simulation of autonomous robotic navigation in a two-dimensional environment containing static and dynamic obstacles. The project focuses on collision prediction, autonomous movement, and obstacle avoidance through rule-based decision-making.

The robot evaluates potential movements against existing obstacle positions and predicted dynamic obstacle coordinates before executing its next movement.

## Implementation

- Two-dimensional grid-based navigation.
- Static and dynamic obstacle representation.
- Predictive collision detection.
- Autonomous movement and obstacle avoidance.
- Boundary constraints and position tracking.
- Real-time simulation using Matplotlib.

## Simulation

The environment represents the robot in blue, static obstacles in red, and the moving obstacle in orange. Robot and obstacle positions are updated at discrete time intervals throughout the simulation.

The recorded simulation is available in [Simulation-Demo.zip](./Simulation-Demo.zip).

## Execution

Install the required dependency:

`pip3 install matplotlib`

Run the simulation:

`python3 main.py`

## Development Environment

- Language: Python
- Visualization: Matplotlib
- IDE: Visual Studio Code
- Operating System: macOS

**Astitva Bhan**  
MS Robotics | Northeastern University, Boston

Independent project focused on autonomous navigation and robotic motion planning.
