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
        new_row = []
        index = 0
        for item in row:
            if item == "#":
                new_row.append([map.index(row), index])
            index += 1
            
        map_filtered.append(new_row)

load_map(map)
filter_map(map,  map_filtered)

# map: [[".","#"...],[...]]
# map_filtered: [[0,11],[0,13],...[52,1],...] positions of trees

# end_row = max(map_filtered)[0][0]

for tree in map_filtered:
    base = tree
    for tree2 in map_filtered:
        if tree2 == base:
            continue
        if tree2[0] == base[0]:
            for tree3 in map_filtered:
                if tree2 == base or tree3 == base:
                    continue
                if tree3[1] == tree2[1]:
                    squares += 1

print(squares)