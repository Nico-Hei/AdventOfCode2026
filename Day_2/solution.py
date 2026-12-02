waypoints = ["r", "o", "y", "g", "b", "v"]
current_waypoint = "r"

program = []

distance = 0

def load_program():
    program.clear()
    with open("./Day_2/input", "r") as file:
            line = file.readline()
            for letter in line:
                program.append(letter)

def next_waypoint():
    next = program[0]
    program.pop(0)
    return next

def go_to_waypoint(next_index, current_index):
    steps = 0
    if next_index > current_index:
        steps += next_index - current_index
    else:
        steps += 6 + (next_index - current_index)

    return steps
    
load_program()

while program: # as long as a step is in the program not deletet by pop
    next = next_waypoint()
    #print(next)
    distance += go_to_waypoint(waypoints.index(next), waypoints.index(current_waypoint))
    current_waypoint = next

print(distance)

# PART 2:
counted_waypoints = {}
def count_waypoints(dict):
    load_program()
    for waypoint in program:
        if(not f"{waypoint}" in dict):
            dict[f"{waypoint}"] = 1
        else:
            dict[f"{waypoint}"] += 1

    for waypoint in waypoints:
        if waypoint in dict:
            continue
        else:
            dict[f"{waypoint}"] = 0


distance = 0

count_waypoints(counted_waypoints)
while waypoints: 
    current_waypoint = waypoints[0]
    distance += (len(waypoints) - waypoints.index(current_waypoint)) * counted_waypoints[current_waypoint]
    waypoints.pop(0)

print(distance)