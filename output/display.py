from maze.generator import Maze
from maze.solver import solve_maze
from parsing.config_parser import ConfigParser
#RAFA PRA TU CRIAR O LABIRINTO ESCREVE NO TERMINAL python3 -m output.display estando no root do projeto
#Isso ja cria o labirinto perfeito com o 42 no centro, tambem ja fiz a funcao pra 
# escrever a seed do maze no output_maze.txt que é criado no root

class Display_Maze:
    def __init__(self, maze: Maze) -> None:
        self.maze = maze

    def display(self):
        for row in self.maze.grid:
            line = self.upper_line(row)
            print(line)
            line = self.middle_line(row)
            print(line)
        line = self.lower_line(row)
        print(line)

    def upper_line(self, row):
        if not row:
            raise ValueError("Maze must be provided.")
        line = "+"
        for cell in row:
            if cell.direction["N"]:
                line += "---+"
            else:   
                line += "   +"
            return line

    def lower_line(self, row):
        if not row:
            raise ValueError("Maze must be provided.")
        line = "+"
        for cell in row:
            if cell.direction["S"]:
                line += "---+"
            else:
                line += "   +"
        return line

    def middle_line(self, row):
        path = solve_maze(self.maze, ConfigParser())
        if not row:
            raise ValueError("Maze must be provided.")
        line = ""
        for cell in row:
            if cell.direction["W"]:
                line += "|"
            else:
                line += " "
            line += "   "
            if cell in path:
                symbol = "*"
            elif cell.entry:
                symbol = "E"
            elif cell.exit:
                symbol = "X"
            else:
                symbol = " "
        if row[-1].direction["E"]:
            line += "|"
        else:
            line += " "
        return line

    def display(self, maze):
        if not maze:
            raise ValueError("Maze must be provided.")
        for row in maze:
            line = self.upper_line(row)
            print(line)
            line = self.middle_line(row)
            print(line)
        line = self.lower_line(row)
        print(line)


if __name__ == "__main__":
    maze = Maze(height=10, width=10, entry=(2, 7), exit=(9, 9))
    maze.grid_creator()
    maze.fourty_two()
    maze.dfs_backtracing(maze.entry[0], maze.entry[1])

    display = Display_Maze(maze)
    display.display(maze.grid)
    maze.output_hex()
