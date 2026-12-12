data = open("2025/day01/input.txt").read().split("\n")
data = [(line[0],int(line[1:])) for line in data]
print(data)

directions = {"L":-1,
              "R":1}

zeroes = 0

angle = 50
for line in data:
    print(line)
    direction = directions[line[0]]
    for i in range(line[1]):
        angle = (angle + direction) % 100
        if angle == 0:
            zeroes += 1

print(zeroes)