# delivery_agent/planners.py

import heapq
import time

def reconstruct_path(came_from, current):
    """
    Reconstructs the path from the start to the goal node.
    """
    total_path = [current]
    while current in came_from:
        current = came_from[current]
        total_path.insert(0, current)
    return total_path

def manhattan_distance(pos1, pos2):
    """
    Calculates the Manhattan distance heuristic for A*.
    This is an admissible heuristic for a 4-connected grid.
    """
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def uniform_cost_search(grid):
    """
    Performs Uniform-Cost Search on the grid.
    Returns: path, cost, nodes_expanded, runtime
    """
    start_time = time.time()
    
    start_node = grid.start_pos
    goal_node = grid.end_pos
    
    frontier = [(0, start_node)]  # (cost, position)
    heapq.heapify(frontier)
    
    came_from = {}
    cost_so_far = {start_node: 0}
    
    nodes_expanded = 0

    while frontier:
        current_cost, current_pos = heapq.heappop(frontier)
        nodes_expanded += 1

        if current_pos == goal_node:
            path = reconstruct_path(came_from, current_pos)
            runtime = time.time() - start_time
            return path, cost_so_far[goal_node], nodes_expanded, runtime

        for neighbor in grid.get_neighbors(current_pos):
            new_cost = cost_so_far[current_pos] + grid.get_cost(neighbor)
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                heapq.heappush(frontier, (new_cost, neighbor))
                came_from[neighbor] = current_pos

    runtime = time.time() - start_time
    return None, float('inf'), nodes_expanded, runtime # Path not found

def a_star_search(grid):
    """
    Performs A* Search on the grid.
    Returns: path, cost, nodes_expanded, runtime
    """
    start_time = time.time()
    
    start_node = grid.start_pos
    goal_node = grid.end_pos
    
    # (f_cost, g_cost, position)
    # Storing g_cost helps break ties in f_cost, favoring longer paths
    frontier = [(0 + manhattan_distance(start_node, goal_node), 0, start_node)]
    heapq.heapify(frontier)
    
    came_from = {}
    cost_so_far = {start_node: 0}
    
    nodes_expanded = 0

    while frontier:
        _, current_g_cost, current_pos = heapq.heappop(frontier)
        nodes_expanded += 1

        if current_pos == goal_node:
            path = reconstruct_path(came_from, current_pos)
            runtime = time.time() - start_time
            return path, cost_so_far[goal_node], nodes_expanded, runtime

        for neighbor in grid.get_neighbors(current_pos):
            new_cost = cost_so_far[current_pos] + grid.get_cost(neighbor)
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                h_cost = manhattan_distance(neighbor, goal_node)
                f_cost = new_cost + h_cost
                heapq.heappush(frontier, (f_cost, new_cost, neighbor))
                came_from[neighbor] = current_pos

    runtime = time.time() - start_time
    return None, float('inf'), nodes_expanded, runtime # Path not found