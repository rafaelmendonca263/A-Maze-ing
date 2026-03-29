import random


class Cell:
    def __init__(self, y, x, y_len, x_len):
        self.direction = {
                     "N": 1,
                     "E": 1,
                     "S": 1,
                     "W": 1}
        self.x = x
        self.y = y
        self.maze_limit = {
                     "N": 0,
                     "E": 0,
                     "S": 0,
                     "W": 0}

        self.visited = False
        self.entry = False
        self.exit = False
        if y == 0:
            self.maze_limit["N"] = 1
        if y == y_len - 1:
            self.maze_limit["S"] = 1
        if x == 0:
            self.maze_limit["W"] = 1
        if x == x_len - 1:
            self.maze_limit["E"] = 1

    def __repr__(self):
        return f"C({self.x},{self.y})"


class Maze:
    def __init__(self, height, width, entry, exit, output_file, perfect):
        self.height = height
        self.width = width
        self.entry = entry
        self.exit = exit
        self.output_file = output_file
        self.perfect = perfect
        self.paths = 0
        self.grid_creator()
        self.fourty_two()
        if perfect:
            self.dfs_backtracing(self.entry[0], self.entry[1])
        else:
            self.dfs_backtracing(self.entry[0], self.entry[1], False)
            self.verific_imperfect_maze(self.entry[0], self.entry[1])
        self.output_hex()

    def close_cell(self, y, x):
        if self.grid[y][x].entry or self.grid[y][x].exit :
            print("Error: The coordinades of entry and"
                  " exit cannot be in a closed cell.")
            exit(1)
        self.grid[y][x].maze_limit.update({"N": 1, "E": 1, "S": 1, "W": 1})
        self.grid[y - 1][x].maze_limit["S"] = 1
        self.grid[y + 1][x].maze_limit["N"] = 1
        self.grid[y][x + 1].maze_limit["W"] = 1
        self.grid[y][x - 1].maze_limit["E"] = 1

    def grid_creator(self):
        grid = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(Cell(y, x, self.height, self.width))
            grid.append(row)
        self.grid = grid
        self.define_entry(self.entry[0], self.entry[1])
        self.define_exit(self.exit[0], self.exit[1])
        return grid

    def define_entry(self, x, y):
        self.grid[y][x].entry = True
        self.grid[y][x].visited = True

    def define_exit(self, x, y):
        self.grid[y][x].exit = True

    def remove_wall(self, x, y, nx, ny):
        if x == nx and y > ny:
            self.grid[y][x].direction["N"] = 0
            self.grid[ny][nx].direction["S"] = 0
        elif x == nx and y < ny:
            self.grid[y][x].direction["S"] = 0
            self.grid[ny][nx].direction["N"] = 0
        elif y == ny and x < nx:
            self.grid[y][x].direction["E"] = 0
            self.grid[ny][nx].direction["W"] = 0
        elif y == ny and x > nx:
            self.grid[y][x].direction["W"] = 0
            self.grid[ny][nx].direction["E"] = 0

    def dfs_backtracing(self, x, y, perfect = True):
        self.grid[y][x].visited = True
        directions = ["N", "E", "S", "W"]
        try:
            while (True):
                if len(directions) == 0:
                    return
                dir = random.choice(directions)
                directions.remove(dir)
                if dir == "N" and not self.grid[y][x].maze_limit["N"]:
                    if not self.grid[y - 1][x].visited:
                        self.remove_wall(x, y, x, y - 1)
                        self.dfs_backtracing(x, y - 1)
                    elif not perfect and random.random() < 0.09:
                        self.remove_wall(x, y, x, y - 1)
                        self.dfs_backtracing(x, y - 1)

                elif dir == "E" and not self.grid[y][x].maze_limit["E"]:
                    if not self.grid[y][x + 1].visited:
                        self.remove_wall(x, y, x + 1, y)
                        self.dfs_backtracing(x + 1, y)
                    elif not perfect and random.random() < 0.09:
                        self.remove_wall(x, y, x + 1, y)
                        self.dfs_backtracing(x + 1, y)

                elif dir == "S" and not self.grid[y][x].maze_limit["S"]:
                    if not self.grid[y + 1][x].visited:
                        self.remove_wall(x, y, x, y + 1)
                        self.dfs_backtracing(x, y + 1)
                    elif not perfect and random.random() < 0.09:
                        self.remove_wall(x, y, x, y + 1)
                        self.dfs_backtracing(x, y + 1)

                elif dir == "W" and not self.grid[y][x].maze_limit["W"]:
                    if not self.grid[y][x - 1].visited:
                        self.remove_wall(x, y, x - 1, y)
                        self.dfs_backtracing(x - 1, y)
                    elif not perfect and random.random() < 0.09:
                        self.remove_wall(x, y, x - 1, y)
                        self.dfs_backtracing(x - 1, y)
        except RecursionError:
            pass

    def fourty_two(self):
        y = int(self.height / 2)
        x = int(self.width / 2)
        self.close_cell(y, x - 1)
        self.close_cell(y, x - 2)
        self.close_cell(y, x - 3)

        self.close_cell(y, x - 3)
        self.close_cell(y - 1, x - 3)
        self.close_cell(y - 2, x - 3)

        self.close_cell(y, x - 1)
        self.close_cell(y + 1, x - 1)
        self.close_cell(y + 2, x - 1)

        self.close_cell(y, x + 1)
        self.close_cell(y, x + 2)
        self.close_cell(y, x + 3)

        self.close_cell(y, x + 3)
        self.close_cell(y - 1, x + 3)
        self.close_cell(y - 2, x + 3)

        self.close_cell(y - 2, x + 1)
        self.close_cell(y - 2, x + 2)
        self.close_cell(y - 2, x + 3)

        self.close_cell(y, x + 1)
        self.close_cell(y + 1, x + 1)
        self.close_cell(y + 2, x + 1)

        self.close_cell(y + 2, x + 1)
        self.close_cell(y + 2, x + 2)
        self.close_cell(y + 2, x + 3)

    def output_hex(self):
        binarie = ""
        output = ""
        for row in self.grid:
            for cell in row:
                binarie = (str(cell.direction["N"]) +
                           str(cell.direction["E"]) +
                           str(cell.direction["S"]) +
                           str(cell.direction["W"])
                           )
                output += hex(int(binarie, 2))[2:].upper()
            output += '\n'
        output += f"\n{self.entry[0]}, {self.entry[1]}"
        output += f"\n{self.exit[0]}, {self.exit[1]}\n"
        with open("output_maze.txt", "w") as f:
            f.write(output)

    def verific_imperfect_maze(self, x, y):
        for row in self.grid:
            for cell in row:
                cell.visited = False

        if not self.grid[y][x].direction["N"]:
            self.solve_maze(x, y - 1)
        for row in self.grid:
            for cell in row:
                cell.visited = False

        if not self.grid[y][x].direction["E"]:
            self.solve_maze(x + 1, y)
        for row in self.grid:
            for cell in row:
                cell.visited = False

        if not self.grid[y][x].direction["S"]:
            self.solve_maze(x, y + 1)
        for row in self.grid:
            for cell in row:
                cell.visited = False

        if not self.grid[y][x].direction["W"]:
            self.solve_maze(x - 1, y)

    def solve_maze(self, x, y):
        directions = ["N", "E", "S", "W"]
        self.grid[y][x].visited = True
        while (True):
            if len(directions) == 0:
                return
            dir = random.choice(directions)
            directions.remove(dir)
            if self.grid[y][x].exit:
                self.paths += 1
                return
            if dir == "N" and not self.grid[y][x].direction["N"] and not self.grid[y][x].entry:
                if not self.grid[y - 1][x].visited:
                    self.solve_maze(x, y - 1)

            elif dir == "E" and not self.grid[y][x].direction["E"] and not self.grid[y][x].entry:
                if not self.grid[y][x + 1].visited:
                    self.solve_maze(x + 1, y)

            elif dir == "S" and not self.grid[y][x].direction["S"] and not self.grid[y][x].entry:
                if not self.grid[y + 1][x].visited:
                    self.solve_maze(x, y + 1)

            elif dir == "W" and not self.grid[y][x].direction["W"] and not self.grid[y][x].entry:
                if not self.grid[y][x - 1].visited:
                    self.solve_maze(x - 1, y)
