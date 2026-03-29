from maze.generator import Maze
from maze.solver import solve_maze


class Display_Maze:
    def __init__(self, maze: Maze, solver=solve_maze) -> None:
        self.maze = maze
        self.solver = solver

    def build_path_coords(self, directions):
        x, y = self.maze.entry
        path = [(x, y)]

        for d in directions:
            if d == "N":
                y -= 1
            elif d == "S":
                y += 1
            elif d == "E":
                x += 1
            elif d == "W":
                x -= 1

            path.append((x, y))

        return set(path)

    def display(self):
        directions = self.solver(self.maze)
        path_coords = self.build_path_coords(directions)

        for row in self.maze.grid:
            print(self.upper_line(row))
            print(self.middle_line(row, path_coords))
        print(self.lower_line(self.maze.grid[-1]))

    def upper_line(self, row):
        line = "+"
        for cell in row:
            line += "---+" if cell.direction["N"] else "   +"
        return line

    def middle_line(self, row, path_coords):
        line = ""
        for cell in row:
            line += "|" if cell.direction["W"] else " "

            if cell.entry:
                symbol = "E"
            elif cell.exit:
                symbol = "X"
            elif (cell.x, cell.y) in path_coords:
                symbol = "*"
            else:
                symbol = " "

            line += f" {symbol} "

        line += "|" if row[-1].direction["E"] else " "
        return line

    def lower_line(self, row):
        line = "+"
        for cell in row:
            line += "---+" if cell.direction["S"] else "   +"
        return line
