<<<<<<< HEAD
from .parsing.config_parser import parser
from maze.generator import Maze
from output.display import display
=======
>>>>>>> f99f048 (update_solver)


def main():
    config = parser(open("config.txt", "r"))
    maze = Maze(height=10, width=10, entry=(2, 7), exit=(9, 9))
    
    display(maze.grid)



if __name__ == "__main__":
    main()
