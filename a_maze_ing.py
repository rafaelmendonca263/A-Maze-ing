from maze.generator import Maze
import sys
from parsing.config_parser import ConfigParser
from output.display import Display_Maze
from maze.solver import solve_maze


def main():
    try:
        config_parser = ConfigParser(sys.argv[1])
        config = config_parser.parse()
    except IndexError:
        print("ERROR: The program has to be executes: "
              "'python3 a_maze_ing.py config.txt'")
        exit(1)
    maze = Maze(
        config["HEIGHT"],
        config["WIDTH"],
        config["ENTRY"],
        config["EXIT"],
        config["OUTPUT_FILE"],
        config["PERFECT"]
    )

    display = Display_Maze(
        maze,
        lambda m: solve_maze(m, config)
    )
    display.display()
    print(maze.paths)


if __name__ == "__main__":
    main()
