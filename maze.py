"""Escape the Maze - the robot API.

Your code file must define ONE function:

    def escape(robot):
        ...

The robot only knows what is right around it, like a real robot with sensors.
It can use these commands:

    robot.front_is_clear()   -> True if there is no wall in front of the robot
    robot.left_is_clear()    -> True if there is no wall to the robot's left
    robot.right_is_clear()   -> True if there is no wall to the robot's right
    robot.move()             -> one step forward (crashes if there is a wall!)
    robot.turn_left()        -> turn 90 degrees left, without moving
    robot.turn_right()       -> turn 90 degrees right, without moving
    robot.escaped()          -> True if the robot has reached the exit

Extra commands for algorithms that need memory:

    robot.position()         -> (row, column), for example (3, 5)
    robot.facing()           -> "N", "E", "S" or "W"

Mazes are drawn with ⬛ (wall), ⬜ (free cell) and 🤖 (the robot).
The robot always starts facing north (up). Its battery lasts 1000 moves.

To test code against a maze:

    python3 maze.py C1.py M1.txt
"""

import importlib.util
import sys

DIRECTIONS = ["N", "E", "S", "W"]
DELTA = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
BATTERY = 1000

# How mazes are drawn. Emojis all have the same width, so mazes look right
# anywhere (Padlet, chat...). The old keyboard symbols # . R also work.
WALL, FREE, ROBOT, TRAIL = "⬛", "⬜", "🤖", "🟨"


class Crash(Exception):
    pass


class OutOfBattery(Exception):
    pass


class Robot:
    def __init__(self, grid, row, col):
        self._grid = grid
        self._row = row
        self._col = col
        self._dir = 0  # index into DIRECTIONS, 0 = north
        self.steps = 0
        self.path = [(row, col)]

    # --- helpers (not for students) ---
    def _cell_towards(self, turn):
        dr, dc = DELTA[DIRECTIONS[(self._dir + turn) % 4]]
        r, c = self._row + dr, self._col + dc
        if 0 <= r < len(self._grid) and 0 <= c < len(self._grid[r]):
            return self._grid[r][c]
        return "#"  # outside the maze counts as a wall

    # --- sensors ---
    def front_is_clear(self):
        return self._cell_towards(0) != "#"

    def left_is_clear(self):
        return self._cell_towards(-1) != "#"

    def right_is_clear(self):
        return self._cell_towards(1) != "#"

    # --- actions ---
    def move(self):
        if not self.front_is_clear():
            raise Crash(f"crashed into a wall at {self.position()} facing {self.facing()}")
        if self.steps >= BATTERY:
            raise OutOfBattery(f"battery empty after {BATTERY} moves")
        dr, dc = DELTA[DIRECTIONS[self._dir]]
        self._row += dr
        self._col += dc
        self.steps += 1
        self.path.append((self._row, self._col))

    def turn_left(self):
        self._dir = (self._dir - 1) % 4

    def turn_right(self):
        self._dir = (self._dir + 1) % 4

    # --- information ---
    def escaped(self):
        last_row = len(self._grid) - 1
        last_col = len(self._grid[self._row]) - 1
        return self._row in (0, last_row) or self._col in (0, last_col)

    def position(self):
        return (self._row, self._col)

    def facing(self):
        return DIRECTIONS[self._dir]


def load_maze(filename):
    with open(filename, encoding="utf-8") as f:
        text = f.read().replace("\ufe0f", "")  # drop invisible emoji variation marks
    grid = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        line = line.replace(WALL, "#").replace(ROBOT, "R").replace(FREE, ".")
        grid.append(list(line))
    width = max(len(row) for row in grid)
    grid = [row + ["#"] * (width - len(row)) for row in grid]
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == "R":
                row[c] = "."
                return grid, r, c
    raise ValueError(f"{filename}: no robot {ROBOT} found in the maze")


def load_code(filename):
    spec = importlib.util.spec_from_file_location("student_code", filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "escape"):
        raise ValueError(f"{filename}: there is no function called escape(robot)")
    return module.escape


def show(grid, path):
    picture = [[WALL if cell == "#" else FREE for cell in row] for row in grid]
    for r, c in path:
        picture[r][c] = TRAIL
    sr, sc = path[0]
    picture[sr][sc] = ROBOT
    print("\n".join("".join(row) for row in picture))


def main():
    if len(sys.argv) != 3:
        print("usage: python3 maze.py CODE.py MAZE.txt")
        sys.exit(1)
    code_file, maze_file = sys.argv[1], sys.argv[2]
    grid, row, col = load_maze(maze_file)
    escape = load_code(code_file)
    robot = Robot(grid, row, col)

    try:
        escape(robot)
        if robot.escaped():
            result = f"✅ escaped in {robot.steps} steps"
        else:
            result = f"❌ stopped inside the maze after {robot.steps} steps"
    except (Crash, OutOfBattery) as e:
        result = f"❌ {e}"

    show(grid, robot.path)
    print()
    print(f"{code_file} on {maze_file}: {result}")


if __name__ == "__main__":
    main()
