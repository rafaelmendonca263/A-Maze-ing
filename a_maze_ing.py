from parsing.config_parser import parser
from maze.generator import Maze
from output.display import Display_Maze
from maze.solver import solve_maze


def main():
    config = parser()
    maze = Maze(config["HEIGHT"],
                config["WIDTH"],
                config["ENTRY"],
                config["EXIT"],
                config["OUTPUT_FILE"],
                config["PERFECT"])
    display = Display_Maze(maze, lambda m: solve_maze(m, config))
    display.display()


if __name__ == "__main__":
    main()
