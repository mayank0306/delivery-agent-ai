

import sys

class Grid:
    """
    Represents the 2D grid environment for the delivery agent.
    
    This class loads a map from a text file, stores the layout,
    start/end points, and provides methods to interact with the grid.
    """
    def __init__(self, map_file_path):
        """
        Initializes the grid environment from a map file.
        """
        self.grid = []
        self.start_pos = None
        self.end_pos = None
        self.height = 0
        self.width = 0
        self.load_map(map_file_path)

    def load_map(self, map_file_path):
        """
        Parses a .txt file to create the grid map.
        
        'S' denotes the start, 'E' the end, '-1' a wall,
        and other numbers are terrain movement costs.
        """
        try:
            with open(map_file_path, 'r') as f:
                for r, line in enumerate(f):
                    row = []
                    for c, char in enumerate(line.strip().split()):
                        if char == 'S':
                            self.start_pos = (r, c)
                            row.append(1)  # Start on a standard terrain
                        elif char == 'E':
                            self.end_pos = (r, c)
                            row.append(1)  # End on a standard terrain
                        elif char == '-1':
                            row.append(float('inf')) # Obstacles are infinitely costly
                        else:
                            row.append(int(char)) # Terrain costs [cite: 20]
                    self.grid.append(row)
            self.height = len(self.grid)
            self.width = len(self.grid[0]) if self.height > 0 else 0
        except FileNotFoundError:
            print(f"Error: Map file not found at {map_file_path}")
            sys.exit(1)
        except ValueError:
            print(f"Error: Invalid character in map file {map_file_path}. Ensure all values are integers, 'S', 'E', or '-1'.")
            sys.exit(1)

    def is_valid(self, pos):
        """
        Checks if a position (row, col) is within grid bounds and not an obstacle.
        """
        r, c = pos
        return 0 <= r < self.height and 0 <= c < self.width and self.grid[r][c] != float('inf')

    def get_cost(self, pos):
        """
        Returns the movement cost for a given cell.
        """
        r, c = pos
        if self.is_valid(pos):
            return self.grid[r][c]
        return float('inf')

    def get_neighbors(self, pos):
        """
        Gets all valid 4-connected neighbors for a given position[cite: 23].
        """
        r, c = pos
        neighbors = []
        # Up, Down, Left, Right
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            new_r, new_c = r + dr, c + dc
            if self.is_valid((new_r, new_c)):
                neighbors.append((new_r, new_c))
        return neighbors
        
    def add_obstacle(self, pos):
        """
        Adds a dynamic obstacle to the grid at the given position.
        """
        r, c = pos
        if 0 <= r < self.height and 0 <= c < self.width:
            self.grid[r][c] = float('inf')
            print(f"INFO: A dynamic obstacle has appeared at {pos}!")