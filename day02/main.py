instructions = open("day02/input.txt").read()

instructions = "".join([letter * instructions.count(letter) for letter in "rvbgyo"])

total_steps = 0

position = 0

waypoints = "roygbv"

for instruction in instructions:
    print(instruction)
    steps = 0
    while waypoints[position] != instruction or steps == 0:
        position = (position + 1) % len(waypoints)
        steps += 1

    total_steps += steps
    print("\t",total_steps)
    if total_steps == 3315:
        print("test")

print(total_steps)