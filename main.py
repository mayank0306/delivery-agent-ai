# delivery_agent/main.py

from environment import Grid
from planners import uniform_cost_search, a_star_search

def run_experiment(map_file):
    """
    Loads a map, runs both planners, and prints the comparative results.
    """
    print(f"--- Running Experiment on: {map_file} ---")
    grid = Grid(map_file)
    
    # Run Uniform-Cost Search
    ucs_path, ucs_cost, ucs_nodes, ucs_time = uniform_cost_search(grid)
    
    # Run A* Search
    astar_path, astar_cost, astar_nodes, astar_time = a_star_search(grid)
    
    # Print results in a table format [cite: 16]
    print("+----------------------+---------------------+----------------------+")
    print("| Metric               | Uniform-Cost Search | A* Search            |")
    print("+----------------------+---------------------+----------------------+")
    print(f"| Path Cost            | {ucs_cost:<19} | {astar_cost:<20} |")
    print(f"| Nodes Expanded       | {ucs_nodes:<19} | {astar_nodes:<20} |")
    print(f"| Time (seconds)       | {ucs_time:<19.6f} | {astar_time:<20.6f} |")
    print("+----------------------+---------------------+----------------------+\n")


def run_dynamic_demo(map_file, obstacle_pos, replan_step):
    """
    Demonstrates dynamic replanning with A*.
    """
    print(f"--- Running Dynamic Replanning Demo on: {map_file} ---")
    
    # 1. Initial Plan
    print("\n[Phase 1] Agent is calculating initial path...")
    grid = Grid(map_file)
    initial_path, _, _, _ = a_star_search(grid)
    if not initial_path:
        print("No initial path found. Cannot run demo.")
        return
        
    print(f"Initial path found: {initial_path}")

    # 2. Simulate Movement and Introduce Change
    print(f"\n[Phase 2] Agent starts moving. An obstacle will appear at step {replan_step}.")
    current_pos = grid.start_pos
    for i in range(len(initial_path) - 1):
        if i == replan_step:
            # Add the dynamic obstacle to the grid
            grid.add_obstacle(obstacle_pos)
            current_pos = initial_path[i] # This is the agent's current position
            break
        print(f"Agent moves to {initial_path[i+1]}...")
    
    # 3. Detect and Replan [cite: 14]
    print(f"\n[Phase 3] Agent is at {current_pos}. Replanning new path to goal...")
    
    # The agent's current position is the new start
    grid.start_pos = current_pos
    
    new_path, new_cost, _, _ = a_star_search(grid)
    
    if new_path:
        print(f"New path found from {current_pos}: {new_path}")
        # Combine the path taken so far with the new path
        final_path = initial_path[:replan_step+1] + new_path[1:]
        print(f"\nAgent's final combined path: {final_path}")
    else:
        print("Agent could not find a new path after obstacle appeared.")
    print("\n--- Dynamic Demo Finished ---\n")


if __name__ == "__main__":
    # Define map files [cite: 15]
    static_maps = ["maps/small.txt", "maps/medium.txt", "maps/large.txt"]
    dynamic_map = "maps/dynamic.txt"

    # Run experiments on static maps
    for map_file in static_maps:
        run_experiment(map_file)
        
    # Run the dynamic replanning demo
    # The obstacle will appear at (3, 3), which is on the initial path
    obstacle_location = (3, 3) 
    # The agent will detect the obstacle after taking 3 steps
    detection_step = 3
    run_dynamic_demo(dynamic_map, obstacle_location, detection_step)