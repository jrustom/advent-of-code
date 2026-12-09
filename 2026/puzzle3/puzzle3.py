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

print(corners_count)
