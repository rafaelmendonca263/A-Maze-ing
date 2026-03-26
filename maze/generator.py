import random


class Cell:
    def __init__(self, y, x, y_len, x_len):
        self.direction = {
                     "N": True,
                     "E": True,
                     "S": True,
                     "W": True}
        self.x = x
        self.y = y
        self.maze_limit = {
                     "N": False,
                     "E": False,
                     "S": False,
                     "W": False}

        self.visited = False
        self.entry = False
        self.exit = False
        if y == 0:
            self.maze_limit["N"] = True
        if y == y_len - 1:
            self.maze_limit["S"] = True
        if x == 0:
            self.maze_limit["W"] = True
        if x == x_len - 1:
            self.maze_limit["E"] = True

    def __repr__(self):
        return f"C({self.x},{self.y})"


class Maze:
    def __init__(self, height, width, entry=(0, 0), exit=(0, 0)):
        self.height = height
        self.width = width
        self.entry = entry
        self.exit = exit

    def grid_creator(self):
        grid = []

        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(Cell(y, x, self.height, self.width))
            grid.append(row)
        for row in grid:
            print(row)
        self.grid = grid
        self.define_entry(self.entry[0], self.entry[1])
        self.define_exit(self.exit[0], self.exit[1])
        return grid

    def define_entry(self, x, y):
        self.grid[y][x].entry = True
        self.grid[y][x].visited = True

    def define_exit(self, x, y):
        self.grid[y][x].exit = True

    def wall_delelte(self, x, y, nx, ny):
        if x == nx and y > ny:#N
            self.grid[y][x].direction["N"] = False
            self.grid[ny][nx].direction["S"] = False
        elif x == nx and y < ny:#S
            self.grid[y][x].direction["S"] = False
            self.grid[ny][nx].direction["N"] = False

        elif y == ny and x < nx:#E
            self.grid[y][x].direction["E"] = False
            self.grid[ny][nx].direction["W"] = False

        elif y == ny and x > nx:#W
            self.grid[y][x].direction["W"] = False
            self.grid[ny][nx].direction["E"] = False

    def algoritm(self, x, y):
        current = self.grid[y][x]
        current.visited = True

        directions = ["N", "S", "W", "E"]
        while (True):
            if len(directions) == 0:
                return
            dir = random.choice(directions)
            directions.remove(dir)
            if dir == "N" and not self.grid[y][x].maze_limit["N"]:
                if not self.grid[y - 1][x].visited:
                    self.wall_delelte(x, y, x, y - 1)
                    self.algoritm(x, y - 1)
            elif dir == "E" and not self.grid[y][x].maze_limit["E"]:
                if not self.grid[y][x + 1].visited :
                    self.wall_delelte(x, y, x + 1, y)
                    self.algoritm(x + 1, y)
            elif dir == "S" and not self.grid[y][x].maze_limit["S"]:
                if not self.grid[y + 1][x].visited:
                    self.wall_delelte(x, y, x, y + 1)
                    self.algoritm(x, y + 1)
            elif dir == "W" and not self.grid[y][x].maze_limit["W"]:
                if not self.grid[y][x - 1].visited:
                    self.wall_delelte(x, y, x - 1, y)
                    self.algoritm(x - 1, y)


if __name__ == "__main__":
    maze = Maze(height=5, width=5, entry=(0, 0), exit=(3, 2))
    maze.grid_creator()
    maze.algoritm(0, 0)
