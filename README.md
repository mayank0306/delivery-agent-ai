# CSA2001 - Autonomous Delivery Agent Project

This project implements and compares pathfinding algorithms for an autonomous agent navigating a 2D grid.

## Features

-   Models a 2D grid environment with static obstacles and variable terrain costs.
-   Implements **Uniform-Cost Search** and **A\* Search** with a Manhattan distance heuristic.
-   Includes a demonstration of **dynamic replanning** where the agent adapts to a new obstacle.
-   Provides experimental comparison of algorithms based on path cost, nodes expanded, and execution time.

## How to Run

### Dependencies

-   Python 3.x

No external libraries are required.

### Execution

To run the experiments and the dynamic demo, execute the `main.py` script from the root `delivery_agent` directory:

```bash
python main.py
```

The script will run the planners on all test maps (`small.txt`, `medium.txt`, `large.txt`) and print the results to the console. It will then run the dynamic replanning scenario using `dynamic.txt`.