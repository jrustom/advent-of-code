# Store dictionary of each id linked to all its connections (list)
# find how many have exactly 2 connections (should be 4)

"""
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
from collections import defaultdict
import copy 

# Build map dictionary
map_connections = defaultdict(set)
with open("input.txt", "r") as input:
    for map_element in input:
        id, connections = map_element.strip().split("-")

        for connection in connections.split(','):
            map_connections[id].add(connection)
            map_connections[connection].add(id)


# Strip away outer layer until you're left with a single node or just a row/col (can be detected since they will all have degree of <= 2)

# go over all the nodes, find those that are 2 or 3 connection, when you find one
# - look at its connections, and remove itself from those, then remove it from the list

max_edge_degree = 3

map_connections_cpy = copy.deepcopy(map_connections)
while True:
    for id, connections in list(filter(lambda item: len(item[1]) <= max_edge_degree, map_connections_cpy.items())):
        for connection in connections:
            map_connections_cpy[connection].remove(id)
        
        del map_connections_cpy[id]

    
    if len(map_connections_cpy) == 1:
        # found middle
        print(list(map_connections_cpy.keys())[0])
        break
    elif len(list(filter(lambda item: len(item[1]) <= 2, map_connections_cpy.items()))) == len(map_connections_cpy):
        # only a single col/row left, adjust the max_edge_degree
        max_edge_degree = 1

# Part 2
# coordinates[1] = (47,30)
# coordinates[2] = (29,59)
# coordinates[3] = (56,35)


# seen is just below
virtual_coordinates = [
    []
]
seen = set()

# only care about virtual coords of 1,2,3 and 2026
vc_values = {}

def save_vc_value(id, vc: tuple):
    if id == "1" or id == "2" or id == "3" or id == "2026":
        vc_values[id] = vc

# in fact, we can just say one of them is down, and then get all the virtual coordinates of the first column (just check which connections have 3 connections, and go on until you get one with 2, the bottom left corner)

# now if we define a way to go from left to right we can go across the entire map

# given two virtual coordinates on the left, upper and lower left, at this point it'll only have one connection left that hasn't been used (right), so just set it, and we can actually do this the rest of the way?? the up and down should be in the seen, since the col is seen 

# Find top left corner
tl_corner = list(filter(lambda item: len(item[1]) == 2, map_connections.items()))[0][0]

virtual_coordinates[0].append(tl_corner)
seen.add(tl_corner)
save_vc_value(tl_corner, (0,0))


# Find the entire left row
bottom_neighbor = map_connections[tl_corner].pop()
while len(map_connections[bottom_neighbor]) == 3:
    virtual_coordinates.append([bottom_neighbor])
    seen.add(bottom_neighbor)
    save_vc_value(bottom_neighbor, (len(virtual_coordinates)-1,0))

    bottom_neighbor = next(filter(lambda con: len(map_connections[con]) <= 3 and con not in seen, map_connections[bottom_neighbor]))

# now we are at bottom left corner
virtual_coordinates.append([bottom_neighbor])
seen.add(bottom_neighbor)
save_vc_value(bottom_neighbor, (len(virtual_coordinates)-1,0))



col = 1
while len(virtual_coordinates) * len(virtual_coordinates[0]) < len(map_connections):
    # work from top to bottom
    for i in range(len(virtual_coordinates)):
        # should only be 1 connection to our left that isn't in seen, find it
        right_conn = next(filter(lambda con: con not in seen, map_connections[virtual_coordinates[i][col-1]]))

        virtual_coordinates[i].append(right_conn)
        seen.add(right_conn)
        save_vc_value(right_conn, (i,col))

    col += 1


# Map virtual to physical coordinates - each move will be either true (1) or reverse (-1)

virtual_1 = vc_values["1"]
virtual_2 = vc_values["2"]
virtual_3 = vc_values["3"]

# going_right should tell us how to move in the real dimension in order to move to the right by 1 in the virtual dimension

# find going right - find the difference in virtual, and find the corresponding difference in real dim
right_diff = abs(virtual_2[1] - virtual_1[1])
if right_diff == 18: # first pos
    going_right = (0, 1 if virtual_1[1] > virtual_2[1] else -1) # real 1 is larger valued than 2, so if going right is same dir it needs to be same in virtual
elif right_diff == 29: # second pos
    going_right = (1, 1 if virtual_1[1] < virtual_2[1] else -1) # real 1 is larger valued than 2, so if going right is same dir it needs to be same in virtual
else:
    raise ValueError("Should not be possible")


if 1 - going_right[0] == 1:
    going_down = (1 - going_right[0], 1 if virtual_1[0] < virtual_2[0] else -1)
else:
    going_down = (1 - going_right[0], 1 if virtual_1[0] > virtual_2[0] else -1)

# Find 7 from virtual 1
virtual_2026 = vc_values["2026"]

real_1 = (47, 30)

real_2026 = [-1, -1]

if virtual_2026[0] >= virtual_1[0]: # if 2026 is on the way down from 1
    real_2026[going_down[0]] = (real_1[going_down[0]] + abs(virtual_2026[0] - virtual_1[0]) * going_down[1])
else:
    real_2026[going_down[0]] = (real_1[going_down[0]] - abs(virtual_2026[0] - virtual_1[0]) * going_down[1])

if virtual_2026[1] >= virtual_1[1]: # if 7 is on the way right from 1
    real_2026[going_right[0]] = (real_1[going_right[0]] + abs(virtual_2026[1] - virtual_1[1]) * going_right[1])
else:
    real_2026[going_right[0]] = (real_1[going_right[0]] - abs(virtual_2026[1] - virtual_1[1]) * going_right[1])

print(real_2026)

# why its sometimes giving 62 44 and soemtimes 32 44?
