
def upper_line(Maze):
    if not Maze:
        raise ValueError("Maze must be provided.")
    line = "+"
    for cell in Maze:
        if cell["N"] is True:
            line += "---+"
        else:
            line += "   +"
    return line


def lower_line(Maze):
    if not Maze:
        raise ValueError("Maze must be provided.")
    line = "+"
    for cell in Maze:
        if cell["S"] is True:
            line += "---+"
        else:
            line += "   +"
    return line


def middle_line(Maze):
    if not Maze:
        raise ValueError("Maze must be provided.")
    line = ""
    for cell in Maze:
        if cell["W"] is True:
            line += "|"
        else:
            line += " "
        line += "   "
    if Maze[-1]["E"] is True:
        line += "|"
    else:
        line += " "
    return line


def display(Maze):
    if not Maze:
        raise ValueError("Maze must be provided.")
    for row in Maze:
        line = upper_line(row)
        print(line)
        line = middle_line(row)
        print(line)
    line = lower_line(row)
    print(line)


if __name__ == "__main__":
    Cell1 = {"N": True, "E": True, "S": True, "W": True}
    Cell2 = {"N": True, "E": True, "S": True, "W": True}
    Cell3 = {"N": True, "E": True, "S": True, "W": True}
    Cell4 = {"N": True, "E": True, "S": True, "W": True}
    Cell5 = {"N": True, "E": True, "S": True, "W": True}
    Cell6 = {"N": True, "E": True, "S": True, "W": True}
    Cell7 = {"N": True, "E": True, "S": True, "W": True}
    Cell8 = {"N": True, "E": True, "S": True, "W": True}
    Maze = [[Cell1, Cell2, Cell3, Cell4], [Cell5, Cell6, Cell7, Cell8]]
    display(Maze)
