# count the number of times that four trees occur exactly at the four corners of a grid-aligned square.
# tress: # ground: .
# Square, same distance x1,x2 y1,y2

map = []
map_filtered = [] # only trees

squares = 0

def load_map(map):
    with open("./Day_3/input", "r") as file:
        end_of_file = False
        while True:
            line = file.readline()
            if line:
                map_line = []
                for char in line:
                    map_line.append(char)
                map.append(map_line)
            else:
                break

def filter_map(map, map_filtered):
    for row in map:
        new_row = [] # rows only x values, row values are row index + 1
        index = 0
        for item in row:
            if item == "#":
                new_row.append(index)
            index += 1
            
        map_filtered.append(new_row)

load_map(map)
filter_map(map,  map_filtered)

# map: [[".","#"...],[...]]
# map_filtered: [[11,12,34,...],[39,42,...]] positions of trees

# end_row = max(map_filtered)[0][0]

for row in map_filtered:
    for tree in row:
        if len(row) < 2:
            break
        base = tree
        second = row[1]
        distance = second - base

        try:
            map_filtered[distance][base] and map_filtered[distance][second]
            squares += 1 
            print("Yes")
        except:
            None

        row.pop(0)
    map_filtered.pop(0)

print(squares)