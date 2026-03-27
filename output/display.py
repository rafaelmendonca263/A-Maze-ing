from maze.generator import Maze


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
    maze = Maze(height=19, width=19, entry=(0, 0), exit=(18, 18))
    maze.grid_creator()
    maze.fourty_two()
    maze.dfs_backtracing(0, 0)

    display(maze.grid)
    maze.output_hex()
