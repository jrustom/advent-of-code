
"""
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B

"""
from collections import defaultdict

with open("./input.txt", "r") as input:
    # nodename: dict{type: list of }
    nodes = defaultdict(lambda: defaultdict(list))

    # Build the nodes dict
    for line in input:
        node_name, rest = (part.strip() for part in line.split("is"))
  
        # find out what type of node it is
        rest = [part.strip() for part in rest.split(" ")]

        if "at" in rest: # exact coords
            nodes[node_name] = ("direct", *tuple(rest[-1].split(",")))
        elif "from" in rest: # relative coords
            if node_name not in nodes or nodes[node_name] != "direct": 
                nodes[node_name] = ("relative", *tuple(rest[-3].split(",")), rest[-1])
        elif "between" in rest: # between coords
            left, right = rest[-3], rest[-1]
            if node_name not in nodes or nodes[node_name][0] != "direct": 
                nodes[node_name] = ("between", left, right)
            if left not in nodes or :
                nodes[left] = ("left", node_name, right)
            if right not in nodes:
                nodes[right] = ("right", left, node_name)

    seen_nodes = set()


    # we need to store all the rules of between, left, relative, right, and just go through them all

    # Takes node name (e.g: shovel, A, B, etc)
    def find_node_coords(node_title: str) -> tuple[str,str]:
        if node_title in seen_nodes and nodes[node_title][0] != "direct":
            raise ValueError("Loop found")
        seen_nodes.add(node_title)

        print(node_title)
        node_coords = nodes[node_title]
        print(node_coords)
        
        match node_coords[0]:
            case "direct":
                return tuple(node_coords[1:])
            case "relative":
                rel_node_coords = find_node_coords(node_coords[-1])
                return (str(int(rel_node_coords[0]) + int(node_coords[1])), str(int(rel_node_coords[1]) + int(node_coords[2])))
            case "between":
                node_1 = find_node_coords(node_coords[1])
                node_2 = find_node_coords(node_coords[2])
                return (str((int(node_1[0]) + int(node_2[0])) // 2), str((int(node_1[1]) + int(node_2[1])) // 2))
            case "left":
                middle = find_node_coords(node_coords[1])
                right = find_node_coords(node_coords[2])  
                return (str(int(middle[0])*2 - int(right[0])), str((int(middle[1])*2 - int(right[1]))))
            case "right":
                middle = find_node_coords(node_coords[2])
                left = find_node_coords(node_coords[1])  
                return (str(int(middle[0])*2 - int(left[0])), str((int(middle[1])*2 - int(left[1]))))
            case _:
                raise ValueError("Should not be possible")

    # print(find_node_coords("SHOVEL"))
    print(find_node_coords(("X"))) #
    # problem is X is relative to Y, okay find Y but Y is not in dict
    # however D is between Y and Z, so if we know D and Z, we cna find Y
