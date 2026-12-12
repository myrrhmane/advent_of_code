board = open("day09/input.txt").read().split("\n")
board = [list(line) for line in board]

# check adjacent connections
#       1
#      2#3
#       4

connections = {(False, False, False, False): "#",
               (True, False, False, True) : "|",
               (False, True, True, False) : "-",
               (True, True, False, False) : "J",
               (True, False, True, False) : "L",
               (False, True, False, True) : "7",
               (False, False, True, True) : "F"}

fixed = -1
while fixed != 0:
    fixed = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            trace = board[i][j]
            if trace == ".":
                conn = [False, False, False, False]
                for a, d in enumerate([(0,-1), (-1,0), (0,1), (1,0)]):
                    di = i + d[0]
                    dj = j + d[1]
                    if di in range(0,len(board)) and dj in range(0,len(board[i])):
                        if d == (0,-1) and board[di][dj] in ("|", "F", "7", "."):
                            conn[a] = True
                        elif d == (-1, 0) and board[di][dj] in ("F", "-", "L", "."):
                            conn[a] = True
                        elif d == (0, 1) and board[di][dj] in ("-", "J", "7", "."):
                            conn[a] = True
                        elif d == (1, 0) and board[di][dj] in ("|", "J", "L", "."):
                            conn[a] = True
                print(i,j,trace,conn)
                conn = tuple(conn)
                if conn in connections.keys():
                    fixed += 1
                    board[i][j] = connections[conn]

    for row in board:
        print("".join(row))
    print(f"fixed {fixed} traces")
    input()

                    