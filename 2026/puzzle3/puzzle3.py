# Get input into a 2d array
grid = []

with open("./input.txt", 'r') as input:
    for line in input:
        grid.append(list(line.strip()))

max_height, max_width = len(grid), len(grid[0])

# collect all trees positions
trees = []
for i in range(len(grid)):
    trees.append([])
    for j in range(len(grid[0])):
        if grid[i][j] == '#':
            trees[i].append(j)


corners_count = 0

for i in range(len(trees)-1): # work through each row
    top_row = trees[i]

    # Find starting positions
    if len(top_row) < 2:
        continue

    for tl_index in range(len(top_row)-1):
        # check for top right, bottom left, bottom right
        for tr_index in range(tl_index+1, len(top_row)):

            tl, tr = top_row[tl_index], top_row[tr_index]

            # go through the rest of the rows and see if they have tl, tr
            if (i + (tr-tl)) >= len(trees):
                continue
            bottom_row = set(trees[i + (tr - tl)])

            if tl in bottom_row and tr in bottom_row:
                corners_count += 1

# print(corners_count)

# part 2 - check for only rotated ones
for i in range(len(trees)-2): # work through each row
    tl_row = trees[i]

    for tl in tl_row: # can go all the way to the end for top left
        for j in range(i+1, len(trees)-1):
            # find tr which is in next row
            tr_row = trees[j]

            for tr in tr_row:  
                if tr <= tl:
                    continue

                right_travel, down_travel = tr - tl, j - i

                # make sure its not out of bounds
                if (i + right_travel + down_travel >= len(trees)):
                    continue
                elif (tl - down_travel) in trees[i + right_travel] and (tr - down_travel) in trees[i+right_travel + down_travel]:
                    corners_count += 1

                    # right travel becomes down travel for bl
                    # down travel becomes left travel for bl


print(corners_count)
