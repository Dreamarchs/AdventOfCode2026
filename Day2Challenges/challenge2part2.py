challenge_file = open("challenge2.txt", "r")

char_dict = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}
rainbow_list = ["r", "o", "y", "g", "b", "v"]
movement_counter = 0
movement_commands = []

with challenge_file as f:
    for char in f.read():
        if char.strip() not in char_dict:
            char_dict[char.strip()] = 1
        else:
            char_dict[char.strip()] += 1
print(char_dict.items())


for char in char_dict:
    if char in char_dict:
        for i in range(char_dict[char]):
            movement_commands.append(char)

print("The new command list is: ", movement_commands)

x = 0
for i in range(0, len(movement_commands)):
    p1 = movement_commands[i]
    p2 = rainbow_list[x]
    print("The target position is: ", p1)
    print("The current position is: ", p2)
    if p1 == p2:
        movement_counter += 6
    while p1 != p2:
        movement_counter += 1
        x += 1
        if x == 6:
            x = 0
        p2 = rainbow_list[x]
        print("new p2 is: ", p2)
    
print("The final movement count is: ", movement_counter)


