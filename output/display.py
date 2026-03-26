from ..maze.generator import Maze
def upper_line(row):
    if not row:
        raise ValueError("Maze must be provided.")
    line = "+"
    for cell in row:
        if cell.direction["N"] is True:
            line += "---+"
        else:
            line += "   +"
    return line


def lower_line(row):
    if not row:
        raise ValueError("Maze must be provided.")
    line = "+"
    for cell in row:
        if cell.direction["S"] is True:
            line += "---+"
        else:
            line += "   +"
    return line


def middle_line(row):
    if not row:
        raise ValueError("Maze must be provided.")
    line = ""
    for cell in row:
        if cell.direction["W"] is True:
            line += "|"
        else:
            line += " "
        line += "   "
    if row[-1].direction["E"] is True:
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
    maze = Maze(height=20, width=20, entry=(0, 0), exit=(19, 19))
    maze.grid_creator()
    maze.algoritm(0, 0)
    
    display(maze.grid)
