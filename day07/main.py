instructions = open("day07/input.txt").read().split("\n")

target = "SHOVEL"

shovel = [instruction for instruction in instructions if target in instruction][0]
instructions = [instruction.split() for instruction in instructions if target not in instruction]

points = {}

shovel = shovel.split()
shovel_between = (shovel[-3], shovel[-1])
print(shovel_between)

stack = []
stack.append(shovel_between[0])
stack.append(shovel_between[1])

while len(stack) != 0:
    current = stack.pop(-1)
    success = False
    relevant_instruction = "none"
    for instruction in instructions:
        if current == instruction[0]:
            relevant_instruction = instruction
            break
    if relevant_instruction == "none":
        print(f"{current} is not given by explicit instruction")
        relevant_instruction_alt = [instruction for instruction in instructions if current in instruction][0]
        print(f"somewhat relevant instructions: {relevant_instruction_alt}")
        components = [relevant_instruction_alt[0], relevant_instruction_alt[3], relevant_instruction_alt[5]]
        print(f"somewhat relevant instructions: {components}")

        input()
    # relevant_instruction = [instruction for instruction in instructions if current in instruction[0]][0]
    print(stack, current, relevant_instruction)
    # input()
    if "at" in relevant_instruction:
        success = True
        coords = tuple([int(coord) for coord in relevant_instruction[-1].split(",")])
        points[current] = coords
    else:
        if "between" in relevant_instruction:
            point1 = relevant_instruction[-3]
            point2 = relevant_instruction[-1]
            if point1 in points.keys() and point2 in points.keys():
                point1coords = points[point1]
                point2coords = points[point2]
                coords = (abs(point2coords[0] + point1coords[0])//2,
                          abs(point2coords[1] + point1coords[1])//2)
                points[current] = coords
            else:
                stack.append(current)
                if point1 not in points.keys():
                    stack.append(point1)
                if point2 not in points.keys():
                    stack.append(point2)
        elif "from" in relevant_instruction:
            point_from = relevant_instruction[-1]
            if point_from in points.keys():
                from_coords = relevant_instruction[2].split(",")
                from_coords = (int(from_coords[0]),
                               int(from_coords[1]))
                coords = points[point_from]
                coords = (coords[0] + from_coords[0],
                          coords[1] + from_coords[1])
                points[current] = coords
            else:
                stack.append(current)
                stack.append(point_from)



        # next_point = relevant_instruction[-1]
        # stack.append(current)
        # stack.append(next_point)

shovel_point = ((points[shovel_between[0]][0] + points[shovel_between[1]][0])//2,
                (points[shovel_between[0]][1] + points[shovel_between[1]][1])//2)

print(shovel_point)

print("X" in points.keys())

#some points are between two unknown points
#we need to be able to extrapolate from the one point,
#   and the between point to the other unknown point

#if A is (0,0)
#and B is (0,2) and between A and C
#then C is at (0,4