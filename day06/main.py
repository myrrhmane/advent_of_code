data = open("day06/input.txt").read().split("\n")

graph = {}

for line in data:
    line_split = line.split("-")
    start = line_split[0]
    ends = line_split[1].split(",")

    for end in ends:
        if start in graph:
            graph[start].append(end)
        else:
            graph[start] = [end]

        if end in graph:
            graph[end].append(start)
        else:
            graph[end] = [start]

corners = []
for node in graph.keys():
    if len(graph[node]) == 2:
        corners.append(node)

history = {key : [] for key in graph.keys()}

for corner in corners:
    distances = {key : float("inf") if key != corner else 0 for key in graph.keys()}
    visited = {key : False for key in graph.keys()}
    previous = {key : [] for key in graph.keys()}

    queue = [key for key in graph.keys()]


    while queue:
        queue = sorted(queue, key=distances.get)
        current = queue.pop(0)
        neighbours = graph[current]
        neighbours = sorted(neighbours, key=distances.get)
        #print(current, neighbours, queue)
        #input()
        for neighbour in neighbours:
            if not visited[neighbour]:
                new_distance = distances[current] + 1
                if new_distance < distances[neighbour]:
                    distances[neighbour] = new_distance
                    prev = previous[current]
                    prev.append(current)
                    previous[neighbour] = prev

    for node in distances.keys():
        history[node].append(distances[node])

for node in history.keys():
    node_history = history[node]
    #print(node, node_history, node_history[0], dist)
    if len(set(node_history)) == 1:
        print("middle: ", node, node_history)

number_of_lights = len(history.keys())
grid_size = int(number_of_lights ** 0.5) - 1
grid = [[None for _ in range(grid_size + 1)] for __ in range(grid_size + 1)]

corner0 = 1
cornerA = 2

point_0 = corners[corner0]
point_A = corners[cornerA]

print(corners)

import numpy as np
grid = np.array(grid)




for node in history.keys():

    d0 = history[node][corner0]
    dA = history[node][cornerA]
    y = (d0 + dA - grid_size) // 2
    x = d0 - y
    # if node in ["1","2","3","2026"]:
    #     print(node,x,y)
    grid[x][y] = node


grid = np.array(grid)
# grid = np.flip(grid,0)
while True:
    for row in grid:
        print("-".join(row))

    print(grid[47][30])

    for x in range(len(grid)):
        for y in range(len(grid[1])):
            if grid[x][y] in ["1","2","3","2026"]:
                print(grid[x][y],x,y)

    grid = np.rot90(grid)
    input()

#need to try all 8 possible orientations (rotations, transpositions) until 1, 2, and 3 align
# 1 = 47, 30
# 2 = 29, 59
# 3 = 56, 35