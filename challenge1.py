
challenge_file = open("day1Challenge1.txt", "r")
number_dict = {}
with challenge_file as f:
    for line in f:
        if line.strip() not in number_dict:
            number_dict[line.strip()] = 1
        else:
            number_dict[line.strip()] += 1
#print(sorted(number_dict.items(), key=lambda x: x[1], reverse=True))
sorted_dict = sorted(number_dict.items(), key=lambda x: x[1], reverse=True)
sum = 1
end_sum = 1
for i in range(3):
    sum *= int(sorted_dict[i][0])
    print("top 3 nums are: ", sorted_dict[i][0], sorted_dict[i][1])
    
print("Sum of top 3 numbers is: ", sum)

#print("Last 3 Numbers are: ", sorted_dict[-1][0], sorted_dict[-1][1], sorted_dict[-2][0], sorted_dict[-2][1], sorted_dict[-3][0], sorted_dict[-3][1])

for i in range(3):
    end_sum *= int(sorted_dict[-(i+1)][0])
print("Sum of last 3 numbers is: ", end_sum)
