# # second attempt also not very successful
# will return to this one
# may be overkill but i think i need to create point objects
# that have relations to each other
# so if point a is between b and c
# there could be a relation object (type between) that links a, b and callable
# showing that a is the middle value 
# from would be a vector, with an origin and an endpoint

instructions = open("day07/input.txt").read().split("\n")

unsolved = {}
solved = {}

for instruction in instructions:
    # print(instruction.split())
    instruction_split = instruction.split()
    unsolved[instruction_split[0]] = instruction_split[2:]
    # print(instruction_split[0], unsolved[instruction_split[0]])

for point in unsolved.keys():
    if "at" in unsolved[point]:
        # print(point, unsolved[point])
        coords = tuple(map(int,unsolved[point][-1].split(",")))
        solved[point] = coords
        # print(point,coords)
        unsolved[point] = None

unsolved = {point: unsolved[point] for point in unsolved.keys() if unsolved[point] is not None}

s = -1
while s != 0:
    s = 0
    new_unsolved = {}
    for point in unsolved.keys():
        if "from" in unsolved[point]:
            # print(point, unsolved[point])
            origin = unsolved[point][-1]
            if origin in solved.keys():
                s += 1
                distance = tuple(map(int,unsolved[point][0].split(",")))
                solved[point] = distance + solved[origin]
                unsolved[point] = None
                print(f"solved {point}")
                # print(point,distance,origin)
        elif "between" in unsolved[point]:
            # print("between")
            points = (unsolved[point][-3], unsolved[point][-1])
            for other_point in points:
                if other_point not in unsolved.keys() and other_point not in solved.keys():
                    new_unsolved[other_point] = ""
                    print("\t\t",unsolved[point])
            # print(point,points)
            # 2 different cases
                # either point is between two others
                # or
                # point is one of the two that another is between
                # first case is easy - sum and divide the two points
                # other is harder
                # extrapolate from coords of the two points (same distance along again)
            
    print(f"solved {s} points")

    for new_point in new_unsolved.keys():
        unsolved[new_point] = new_unsolved[new_point]

    unsolved = {point: unsolved[point] for point in unsolved.keys() if unsolved[point] is not None}

        
