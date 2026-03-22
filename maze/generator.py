class Cell:
    def __init__(self):
        self.north = True
        self.east = True
        self.south = True
        self.west = True


class Maze:
    def __init__(self, width, height, entry, exit):
        self.x = width
        self.y = height
        self.entry = entry
        self.exit = exit

    def maze_creator():
        