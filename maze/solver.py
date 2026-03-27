from parsing.config_parser import ConfigParser
from collections import deque
#RAFA PRA TU CRIAR O LABIRINTO ESCREVE NO TERMINAL python3 -m output.display estando no root do projeto
#Isso ja cria o labirinto perfeito com o 42 no centro, tambem ja fiz a funcao pra 
# escrever a seed do maze no output_maze.txt que é criado no root

def get_neighbors(position, maze):
    x, y = position
    cell = maze[y][x]

    direction_bits = {
        "N": 0,
        "E": 1,
        "S": 2,
        "W": 3
    }

    directions = [
        ("N", (x, y - 1)),
        ("S", (x, y + 1)),
        ("W", (x - 1, y)),
        ("E", (x + 1, y))
    ]

    valid_neighbors = []

    for direction, (nx, ny) in directions:
        if 0 <= nx < len(maze[0]) and 0 <= ny < len(maze):
            bit = direction_bits[direction]
            if (cell & (1 << bit)) == 0:
                valid_neighbors.append((direction, (nx, ny)))

    return valid_neighbors


def solve_maze(maze, config_parser: ConfigParser):
    if not maze or not config_parser.ENTRY or not config_parser.EXIT:
        raise ValueError("Maze, entry, and exit must be provided.")
    queue = deque([(config_parser.ENTRY, [config_parser.ENTRY])])
    visited = set([config_parser.ENTRY])
    prev = {}

    while queue:
        current, path = queue.popleft()
        if current == config_parser.EXIT:
            break

        for direction, neighbor in get_neighbors(current, maze):
            if neighbor not in visited and maze[neighbor[1]][neighbor[0]] == 0:
                visited.add(neighbor)
                prev[neighbor] = (current, direction)
                queue.append(neighbor)
    path = []
    node = config_parser.EXIT
    while node != config_parser.ENTRY:
        node, direction = prev[node]
        path.append(direction)
    return path[::-1]
