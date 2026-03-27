from maze.generator import Maze
from maze.solver import solve_maze
from parsing.config_parser import ConfigParser


class Display_Maze:
    def __init__(self, maze: Maze, solver=solve_maze) -> None:
        self.maze = maze
        self.solver = solver

    def display(self):
        path = self.solver(self.maze, ConfigParser())
        for row in self.maze.grid:
            print(self.upper_line(row))
            print(self.middle_line(row, path))
        print(self.lower_line(self.maze.grid[-1]))

    def upper_line(self, row):
        line = "+"
        for cell in row:
            line += "---+" if cell.direction["N"] else "   +"
        return line

    def lower_line(self, row):
        line = "+"
        for cell in row:
            line += "---+" if cell.direction["S"] else "   +"
        return line

    def middle_line(self, row, path):
        line = ""
        for cell in row:
            line += "|" if cell.direction["W"] else " "
            if cell.entry:
                line += " E "
            elif cell.exit:
                line += " X "
            elif cell in path:
                line += " * "
            else:
                line += "   "
        line += "|" if row[-1].direction["E"] else " "
        return line


if __name__ == "__main__":
    maze = Maze(height=10, width=10, entry=(2, 7), exit=(9, 9))
    maze.grid_creator()
    maze.fourty_two()
    maze.dfs_backtracing(maze.entry[0], maze.entry[1])

    display = Display_Maze(maze)
    display.display()
    maze.output_hex()
