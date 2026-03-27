from maze.generator import Maze
#RAFA PRA TU CRIAR O LABIRINTO ESCREVE NO TERMINAL python3 -m output.display estando no root do projeto
#Isso ja cria o labirinto perfeito com o 42 no centro, tambem ja fiz a funcao pra 
# escrever a seed do maze no output_maze.txt que é criado no root

def upper_line(row):
    if not row:
        raise ValueError("Maze must be provided.")
    line = "+"
    for cell in row:
        if cell.direction["N"]:
            line += "---+"
        else:
            line += "   +"
    return line


def lower_line(row):
    if not row:
        raise ValueError("Maze must be provided.")
    line = "+"
    for cell in row:
        if cell.direction["S"]:
            line += "---+"
        else:
            line += "   +"
    return line


def middle_line(row):
    if not row:
        raise ValueError("Maze must be provided.")
    line = ""
    for cell in row:
        if cell.direction["W"]:
            line += "|"
        else:
            line += " "
        line += "   "
    if row[-1].direction["E"]:
        line += "|"
    else:
        line += " "
    return line


def display(maze):
    if not maze:
        raise ValueError("Maze must be provided.")
    for row in maze:
        line = upper_line(row)
        print(line)
        line = middle_line(row)
        print(line)
    line = lower_line(row)
    print(line)


if __name__ == "__main__":
    maze = Maze(height=10, width=10, entry=(2, 7), exit=(9, 9))
    maze.grid_creator()
    maze.fourty_two()
    maze.dfs_backtracing(maze.entry[0], maze.entry[1])

    display(maze.grid)
    maze.output_hex()
