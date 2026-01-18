import random

# Grid size
N = 4

# Directions
DIRECTIONS = ["UP", "DOWN", "LEFT", "RIGHT"]

class WumpusWorld:
    def __init__(self):
        self.grid = [[[] for _ in range(N)] for _ in range(N)]
        self.agent_pos = (0, 0)
        self.gold_collected = False
        self.wumpus_alive = True

        self.place_objects()
        self.add_percepts()

    def place_objects(self):
        # Place Wumpus
        self.wumpus = (random.randint(1, 3), random.randint(1, 3))
        self.grid[self.wumpus[0]][self.wumpus[1]].append("W")

        # Place Gold
        self.gold = (random.randint(1, 3), random.randint(1, 3))
        self.grid[self.gold[0]][self.gold[1]].append("G")

        # Place pits
        self.pits = []
        for _ in range(3):
            pit = (random.randint(1, 3), random.randint(1, 3))
            if pit != self.wumpus and pit != self.gold:
                self.pits.append(pit)
                self.grid[pit[0]][pit[1]].append("P")

    def add_percepts(self):
        for x, y in self.pits:
            self.add_adjacent(x, y, "B")  # Breeze

        wx, wy = self.wumpus
        self.add_adjacent(wx, wy, "S")  # Stench

        gx, gy = self.gold
        self.grid[gx][gy].append("Glitter")

    def add_adjacent(self, x, y, percept):
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < N and 0 <= ny < N:
                self.grid[nx][ny].append(percept)

    def percept(self):
        x, y = self.agent_pos
        return self.grid[x][y]

    def move_agent(self):
        x, y = self.agent_pos
        moves = []

        if x > 0: moves.append((x-1, y))
        if x < N-1: moves.append((x+1, y))
        if y > 0: moves.append((x, y-1))
        if y < N-1: moves.append((x, y+1))

        self.agent_pos = random.choice(moves)

    def check_status(self):
        x, y = self.agent_pos

        if "P" in self.grid[x][y]:
            print("💀 Fell into a pit!")
            return False

        if "W" in self.grid[x][y]:
            print("🐍 Killed by the Wumpus!")
            return False

        if "G" in self.grid[x][y] and not self.gold_collected:
            print("✨ Gold found!")
            self.gold_collected = True
            return False

        return True

    def play(self):
        print("🏹 Starting Wumpus World")
        while True:
            print("\nAgent at:", self.agent_pos)
            print("Percepts:", self.percept())

            if not self.check_status():
                break

            self.move_agent()


# Run the game
world = WumpusWorld()
world.play()
