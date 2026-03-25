import random


class Cell:
    def __init__(self, y, x):
        self.cell = {"N": True,
                     "E": True,
                     "S": True,
                     "W": True}
        self.x = x
        self.y = y
        self.visited = False
        self.entry = False
        self.exit = False
        self.directions = [
            {"N": (x, y - 1)},
            {"S": (x, y + 1)},
            {"W": (x - 1, y)},
            {"E": (x + 1, y)}
        ]

    def __repr__(self):
        return f"C({self.x},{self.y})"


class Maze:
    def __init__(self, height, width, entry, exit):
        self.height = height
        self.width = width
        self.en_x = entry[0]
        self.en_y = entry[1]

    def grid_creator(self):
        grid = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(Cell(y, x))
            grid.append(row)
        for row in grid:
            print(row)
        self.grid = grid
        return grid

    def define_entry(self, x, y):
        self.grid[y][x].entry = True
        self.grid[y][x].visited = True

    def define_exit(self, x, y):
        self.grid[y][x].exit = False

    def algoritm(self):
        self.grid[self.en_y][self.en_x]
        

if __name__ == "__main__":
    maze = Maze(height=5, width=5, entry=[0, 3], exit=[3, 2])
    maze.grid_creator()
    maze.define_entry(0, 3)

    maze.define_exit(3, 2)

