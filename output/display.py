from maze.generator import Maze
from maze.solver import solve_maze
from parsing.config_parser import ConfigParser


class Display_Maze:
    def __init__(self, maze: Maze, solver=solve_maze) -> None:
        self.maze = maze
        self.solver = solver

    def display(self):
        path = self.solver(self.maze)
        for row in self.maze.grid:
            print(self.upper_line(row))
            print(self.middle_line(row, path))
        print(self.lower_line(self.maze.grid[-1]))

    def upper_line(self, row):
        line = "+"
        for cell in row:
            line += "---+" if cell.direction["N"] else "   +"
        return line

    def middle_line(self, row, path):
        if not row:
            raise ValueError("Maze must be provided.")

        line = ""
        for cell in row:
            line += "|" if cell.direction["W"] else " "

            if cell in path:
                symbol = "*"
            elif cell.entry:
                symbol = "E"
            elif cell.exit:
                symbol = "X"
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
