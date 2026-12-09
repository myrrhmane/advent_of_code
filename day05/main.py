#buttons = [9] [*9] [/2] [1->9] [oct] [bksp]

def parse_button(button, value):
    button = button[1:-1]
    next_value = 0
    if button.isdigit():
        if value == 0:
            next_value = int(button)
        else:
            next_value = int(str(value) + button)
    elif button[0] == "*":
        next_value = value * int(button[1:])
    elif button[0] == "/":
        next_value = value // int(button[1:])
    elif "->" in button:
        swap_from = button[0]
        swap_to = button[-1]
        str_value = str(value)
        value_swapped = [swap_to if digit == swap_from else digit for digit in str_value]
        next_value = int("".join(value_swapped))
    elif button == "oct":
        next_value = int(oct(value)[2:])
    elif button == "bksp":
        if len(str(value)) == 1:
            next_value = 0
        else:
            next_value = int(str(value)[:-1])

    if len(str(next_value)) > 4:
        next_value = value

    return next_value

possible = set()
to_visit = []

buttons = open("day05/input.txt").read().split()
#bfs through possible button combos, max is 3

#need to refactor this so the only things going into the queue are current state and next button

visited = set()
unique_values = set()

for button in buttons:
    to_visit.append((button, 0))

while to_visit:
    button_press = to_visit.pop(0)
    if len(to_visit) % 1000 == 0:
        print(len(to_visit), len(visited), len(unique_values), sum(unique_values))
    # input()
    current_button = button_press[0]
    current_value = button_press[1]
    current_state = (current_button, current_value)
    visited.add(current_state)

    next_value = parse_button(current_button, current_value)
    if next_value not in unique_values:
        #print("\t\t",next_value, current_depth)
        unique_values.add(next_value)
    #print("\t", button_press, next_value)

    # if current_depth < 3:
    for button in buttons:
        next_state = (button, next_value)
        if next_state not in visited and next_state not in to_visit:
            to_visit.append((button, next_value))
            #print("->",end="")

print(unique_values)
print(sum(unique_values))
print(len(unique_values))

# while len(to_visit) != 0:
#     print(len(to_visit))
#     next_state = to_visit.pop(0)
#     #print(next_state)
#     #input()
#     next_button = next_state[0]
#     current_value = next_state[1]
#     current_depth = next_state[2]
#     previous_buttons = [b for b in next_state[3]]
#     previous_buttons.append(next_button)
#     next_value = parse_button(next_button,current_value, current_depth)
#     cache[(current_value,next_button)] = next_value
#     #print(cache)
#     #input()
#     if len(str(next_value)) > 4:
#         next_value = current_value
#     #print(current_value, next_button, next_value, current_depth)
#
#     if next_value not in possible:
#         print(next_value, previous_buttons)
#     possible.add(next_value)
#
#     for button in buttons:
#         to_add = (button, next_value, current_depth + 1, previous_buttons)
#         if (next_value, button) not in cache.keys():
#             if to_add not in to_visit and not (current_value == next_value and next_button == button):
#                 to_visit.append((button, next_value, current_depth + 1, previous_buttons))
#         #else:
#             #print(f"{(next_value, button)} already checked")
#             #input()
#
# #print(possible)
# print(sum(possible))
#
# #4946017
# #35332647
# #12044888