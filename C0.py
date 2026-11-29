# C0 - example code (implements A0: "walk straight; when you hit a wall, turn left")
# It is NOT a good algorithm: it gets stuck in many mazes. Can you do better?

def escape(robot):
    while not robot.escaped():
        if robot.front_is_clear():
            robot.move()
        else:
            robot.turn_left()
