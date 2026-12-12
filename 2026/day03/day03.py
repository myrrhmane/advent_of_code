def find__squares(block):
    squares = 0
    # iterate through possible block sizes
    for l in range(1,len(block)):
        # iterate through positions
        print(l,len(block))
        for x in range(len(block) - l):
            for y in range(len(block[x]) - l):
                # rotation pushes each corner along by 1
                for r in range(0,l):

                    corners = []
                    for c in [(0,0+r),(0+r,l),(l-r,0),(l,l-r)]:
                        cx = x + c[0]
                        cy = y + c[1]
                        if 0 <= cx < len(block) and 0 <= cy < len(block[0]):
                            corners.append(block[cx][cy])
                        else:
                            break


                    if len(corners) == 4 and all([corner == "#" for corner in corners]):
                        squares += 1
    return squares

from datetime import datetime

start = datetime.now()

blocks = open("day03/input.txt").read().split("\n\n")

blocks = [block.split("\n") for block in blocks]
blocks = [[list(line) for line in block] for block in blocks]

for block in blocks:
    print("\n".join(["".join([symbol for symbol in line]) for line in block]))
    print(f"squares found: {find__squares(block)}")
    print()

end = datetime.now() - start
print(f"took {end}")