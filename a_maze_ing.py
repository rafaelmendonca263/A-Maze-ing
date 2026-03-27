from parsing.config_parser import parser
from maze.generator import Maze
from output.display import Display_Maze
from maze.solver import solve_maze


def main():
<<<<<<< HEAD
    data = parser()
    maze = Maze(data["WIDTH"], data["HEIGHT"], data["ENTRY"], data["EXIT"], data["OUTPUT_FILE"], data["PERFECT"])
    display(maze.grid)
=======
    config = parser()  # dicionário validado
>>>>>>> 95802734a6f4b866523c028605353fecb42d8928

    maze = Maze(config["HEIGHT"], config["WIDTH"], config["ENTRY"], config["EXIT"])
    display = Display_Maze(maze, lambda m: solve_maze(m, config))  # passa o dict
    display.display()


if __name__ == "__main__":
    main()
