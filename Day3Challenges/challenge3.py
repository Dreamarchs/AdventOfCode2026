#Go through each row of the challenge text, read line by line
#record the coords of the trees and the open spaces
#Then appends those into a List of lists, where each list is a row of the challenge text
#Go row by row checking if each coord has any trees that match the same position in a different row
#Using a counter to count the spaces between our first tree and second tree, see if both rows contain trees in a spot that would make a square
#if so add to a counter that a square has been found

# for the lists of lists, we have to append the x coord as the row even if empty
# them append any y coords that have tree into them

challenge_file = open("challenge3test.txt", "r")

tree_coords: list[list[int]] = []
row_counter = 0
square_counter = 0

with challenge_file as f:
    for line in f.read().splitlines():
        #print(line)
        step_counter = 0
        tree_coords.append([])
        for char in line:
            if char == "#":
                tree_coords[row_counter].append(step_counter)
            step_counter += 1
        row_counter += 1

print("The tree coordinates are: ", tree_coords)

for i in range(0, len(tree_coords)):
    if len(tree_coords[i]) > 0:
        for j in tree_coords[i]:
            for k in range(i + 1, len(tree_coords)):
                if(len(tree_coords[k])) > 0:
                    first_coord = False 
                    second_coord = False
                    if j in tree_coords[k]:
                        print(f"Found {j} in Row {k} as well")
                        first_coord = True
                    if (i-k) + j in tree_coords[i] and (i-k) + j in tree_coords[k]:
                        print(f"Found {(i-k)+j} in I and K")
                        second_coord = True
                    if first_coord == True and second_coord == True:
                        square_counter += 1
                    
print("The total number of squares found is: ", square_counter)