import random

class Cell:
    def __init__(self, y, x):
        self.cell = {"N": True,
                     "E": True,
                     "S": True,
                     "W": True}
        self.visited = False
        self.y = y
        self.x = x

    def __repr__(self):
        return f"C({self.x},{self.y})"


class Maze:
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def maze_creator(self):
        maze_struct = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(Cell(y, x))
            maze_struct.append(row)
        for row in maze_struct:
            print(row)
        return maze_struct


if __name__ == "__main__":
    maze = Maze(height=10, width=10)
    maze.maze_creator()
