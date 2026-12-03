challenge_file = open("challenge2.txt", "r")

movement_counter = 0
rainbow_list = ["r", "o", "y", "g", "b", "v"]
movement_commands = []

with challenge_file as f:
    for char in f.read():
        movement_commands.append(char)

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
print("Then length of the movement commands is: ", len(movement_commands))
