import heapq
import random
import time
import os

# --- 1. SOLVER LOGIC (Unchanged) ---
class PuzzleSolver:
    def __init__(self, size=3):
        self.n = size
        # Goal state: ((1, 2, 3), (4, 5, 6), (7, 8, 0))
        self.goal = tuple(
            tuple((i * self.n + j + 1) % (self.n * self.n) for j in range(self.n))
            for i in range(self.n)
        )
        self.moves = [(-1, 0), (1, 0), (0, -1), (0, 1)] # Up, Down, Left, Right

    def get_zero(self, state):
        for r in range(self.n):
            for c in range(self.n):
                if state[r][c] == 0:
                    return r, c
        return -1, -1

    def manhattan(self, state):
        distance = 0
        for r in range(self.n):
            for c in range(self.n):
                val = state[r][c]
                if val != 0:
                    target_r = (val - 1) // self.n
                    target_c = (val - 1) % self.n
                    distance += abs(r - target_r) + abs(c - target_c)
        return distance

    def get_neighbors(self, state):
        r, c = self.get_zero(state)
        neighbors = []
        for dr, dc in self.moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.n and 0 <= nc < self.n:
                new_state = [list(row) for row in state]
                new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
                neighbors.append(tuple(tuple(row) for row in new_state))
        return neighbors

    def solve_a_star(self, start_state):
        if start_state == self.goal:
            return [start_state]
        
        pq = []
        start_h = self.manhattan(start_state)
        heapq.heappush(pq, (start_h, 0, start_state, [start_state]))
        visited = {start_state: 0}

        while pq:
            f, g, current, path = heapq.heappop(pq)
            if g > visited[current]:
                continue
            if current == self.goal:
                return path

            for neighbor in self.get_neighbors(current):
                new_g = g + 1
                if neighbor not in visited or new_g < visited[neighbor]:
                    visited[neighbor] = new_g
                    h = self.manhattan(neighbor)
                    heapq.heappush(pq, (new_g + h, new_g, neighbor, path + [neighbor]))
        return None

    def generate_puzzle(self, difficulty=20):
        current = self.goal
        for _ in range(difficulty):
            neighbors = self.get_neighbors(current)
            current = random.choice(neighbors)
        return current

# --- 2. TERMINAL VISUALIZATION ---

def clear_screen():
    # Clears terminal: 'cls' for Windows, 'clear' for Mac/Linux
    os.system('cls' if os.name == 'nt' else 'clear')

def print_grid(state):
    print("\n")
    n = len(state)
    line = "+----" * n + "+"
    
    for row in state:
        print(line)
        row_str = "|"
        for cell in row:
            if cell == 0:
                row_str += "    |" # Empty space for 0
            else:
                row_str += f" {cell:2d} |"
        print(row_str)
    print(line)

def main():
    clear_screen()
    print("--- 8-PUZZLE SOLVER (A*) ---")
    
    solver = PuzzleSolver(size=3)
    
    print("Generating puzzle...")
    start_state = solver.generate_puzzle(difficulty=20)
    print("Initial State:")
    print_grid(start_state)
    
    input("Press Enter to solve...")
    
    print("Solving... (this might take a second)")
    path = solver.solve_a_star(start_state)
    
    if path:
        print(f"Solved in {len(path)-1} moves!")
        time.sleep(1)
        
        # Animate the solution
        for i, state in enumerate(path):
            clear_screen()
            print(f"Step {i} / {len(path)-1}")
            print_grid(state)
            time.sleep(0.5) # Pause for 0.5 seconds between moves
            
        print("Done!")
    else:
        print("No solution found.")

if __name__ == "__main__":
    main()