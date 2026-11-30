# Escape the Maze

*[Leer en español](README.md)*

A robot is somewhere inside a maze. Write a program that gets it out of *any* maze.

## Mazes

Mazes are text files. ⬛ is a wall, ⬜ is a free cell and 🤖 is the robot.
(If you can't type emojis, `#` for a wall, `.` for a free cell and `R` for the robot also work.)
The robot escapes when it reaches a free cell on the edge of the maze.

```
⬛⬛⬛⬛⬛⬛⬛
⬛⬜⬜⬜⬛⬜⬛
⬛⬜⬛⬜⬛⬜⬛
⬛⬜⬛🤖⬛⬜⬛
⬛⬜⬛⬛⬛⬜⬛
⬛⬜⬜⬜⬜⬜⬛
⬛⬛⬛⬜⬛⬛⬛
```

## Your code

Your file must define one function, `escape(robot)`. The robot can only sense the cells next to it:

| Command | What it does |
|---|---|
| `robot.front_is_clear()` | `True` if there's no wall in front |
| `robot.left_is_clear()` | `True` if there's no wall to the left |
| `robot.right_is_clear()` | `True` if there's no wall to the right |
| `robot.move()` | One step forward (crashes if there's a wall!) |
| `robot.turn_left()` / `robot.turn_right()` | Turns 90° without moving |
| `robot.escaped()` | `True` once the robot has reached the exit |
| `robot.position()` | `(row, col)`, useful for remembering where you've been |
| `robot.facing()` | `"N"`, `"E"`, `"S"` or `"W"` |

The robot starts facing north (up). Its battery lasts 1000 moves.

See `C0.py` for an example (a bad algorithm: can you do better?).

## Testing

```
python3 maze.py C0.py M0.txt
```

The robot's path (🟨) is drawn on the maze, followed by the result, for example:

```
C3.py on M4.txt: ✅ escaped in 11 steps
```
