# We iterate through the file, 1 line at a time.
# We create a dict and append each new number to it as an entry
# every appearing number which is already in the dict gets increased by 1
# "number": count
dict = {}
three_highest_numbers = []
three_smallest_numbers = []

def number_to_dict(number):
    if(not f"{number}" in dict):
        dict[f"{number}"] = 1
    else:
        dict[f"{number}"] += 1

def highest_to_list():
    #print(dict[max(dict, key=dict.get)])
    for i in range(3):
        highest = max(dict, key=dict.get)
        three_highest_numbers.append(int(highest))
        dict.pop(highest)

def smallest_to_list():
    #print(dict[max(dict, key=dict.get)])
    for i in range(3):
        smallest = min(dict, key=dict.get)
        three_smallest_numbers.append(int(smallest))
        dict.pop(smallest)  

file = open("./Day_1/input", "r")
for line in file:
    number_to_dict(line)

highest_to_list()

solution = three_highest_numbers[0] * three_highest_numbers[1] * three_highest_numbers[2]
print(solution)

smallest_to_list()
solution2 = three_smallest_numbers[0] * three_smallest_numbers[1] * three_smallest_numbers[2]
print(solution2)