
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

# Define system of equations and solve

from sympy import Eq, linsolve, symbols

with open("./input.txt", "r") as input:

    x_eqns = []
    y_eqns = []

    x_symbs = set()
    y_symbs = set()

    for line in input:
        line = line.strip().split(" ")

        
        x_symb, y_symb = symbols(f"{line[0]}_x {line[0]}_y")

        x_symbs.add(x_symb)
        y_symbs.add(y_symb)

        if "at" in line:
            x_coord, y_coord = tuple(int(coord) for coord in line[-1].split(","))
            x_eqns.append(Eq(x_symb, x_coord))
            y_eqns.append(Eq(y_symb, y_coord))
        elif "from" in line:
            rel_x_symb, rel_y_symb = symbols(f"{line[-1]}_x {line[-1]}_y")
            x_symbs.add(rel_x_symb)
            y_symbs.add(rel_y_symb)
            x_diff, y_diff = (int(coord) for coord in line[-3].split(","))
            x_eqns.append(Eq(x_symb - rel_x_symb, x_diff))
            y_eqns.append(Eq(y_symb - rel_y_symb, y_diff))
        elif "between" in line:
            left_x, left_y = symbols(f"{line[-3]}_x {line[-3]}_y")
            right_x, right_y = symbols(f"{line[-1]}_x {line[-1]}_y")
            x_symbs.update([left_x, right_x])
            y_symbs.update([left_y, right_y])
            x_eqns.append(Eq(2*x_symb - left_x - right_x, 0))
            y_eqns.append(Eq(2*y_symb - left_y - right_y, 0))

    x_symbs = list(x_symbs)
    y_symbs = list(y_symbs)

    SHOVEL_symb_x, SHOVEL_symb_y = symbols("SHOVEL_x SHOVEL_y")
    X_symb_x, X_symb_y = symbols("X_x X_y")


    # Solve x and y
    sols_x = list(linsolve(x_eqns, x_symbs))[0]
    sols_y = list(linsolve(y_eqns, y_symbs))[0]

    print(f"{sols_x[x_symbs.index(X_symb_x)]}, {sols_y[y_symbs.index(X_symb_y)]}")

