from parsing.config_parser import ConfigParser
from collections import deque
from maze.generator import Maze
from maze.generator import Cell
#RAFA PRA TU CRIAR O LABIRINTO ESCREVE NO TERMINAL python3 -m output.display estando no root do projeto
#Isso ja cria o labirinto perfeito com o 42 no centro, tambem ja fiz a funcao pra 
# escrever a seed do maze no output_maze.txt que é criado no root

def get_neighbors(position, maze):
    x, y = position
    cell = maze.grid[y][x]
    directions = []
    if cell.direction["N"] == 0:
        directions.append(("N", (x, y - 1)))
    if cell.direction["E"] == 0:
        directions.append(("E", (x + 1, y)))
    if cell.direction["S"] == 0:
        directions.append(("S", (x, y + 1)))
    if cell.direction["W"] == 0:
        directions.append(("W", (x - 1, y)))
    valid_neighbors = []
    for direction, neighbor in directions:
        nx, ny = neighbor
        if 0 <= nx < maze.width and 0 <= ny < maze.height:
            valid_neighbors.append((direction, neighbor))
    return valid_neighbors


def solve_maze(maze, config_parser: ConfigParser):
    entry = config_parser.entry
    exit = config_parser.exit
    queue = deque([(entry, [])])
    visited = set()
    visited.add(entry)

    while queue:
        current_position, path = queue.popleft()
        if current_position == exit:
            return path

        neighbors = get_neighbors(current_position, maze)
        for direction, neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [direction]))

    return None