from parsing.config_parser import parser
from maze.generator import Maze
from output.display import display


def main():
    data = parser()
    maze = Maze(data["WIDTH"], data["HEIGHT"], data["ENTRY"], data["EXIT"], data["OUTPUT_FILE"], data["PERFECT"])
    display(maze.grid)



if __name__ == "__main__":
    main()
