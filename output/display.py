from maze.generator import Maze
from maze.solver import solve_maze


class Display_Maze:
    def __init__(self, maze: Maze, solver=solve_maze) -> None:
        self.maze = maze
        self.solver = solver

    def display(self):
        # Obtemos o caminho como lista de tuplas (x, y)
        path_coords = set(self.solver(self.maze))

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
