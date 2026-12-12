data = open("day08/input.txt").read().split("\n")
data = [line.split(": ")[1] for line in data]
data = [data[0], int(data[1]), int(data[2])]

seed = data[0]
start = data[1]
length = data[2]

password = seed
index = 0
chars = 1
while len(password) <= start + length:
    # index = 0
    # chars = 1
    substring = password[index:index+chars][::-1]
    password += substring
    with open("output.txt", "a") as f:
        f.write(f"{password}\n")
    if index % 1000 == 0:
        print(len(password))
    index += 1
    chars += 1
    # input()

print(password[start-1:start+length-1])
                                