#advent of code day3 2026
from pathlib import Path

#test tree grids, also
tree_grid = Path("aoc_day3_input.txt").read_text(encoding="utf-8").splitlines()

tree_grid = [list(line) for line in tree_grid]

square_count = 0

max_row = len(tree_grid)
max_col = len(tree_grid[0])

#encounter a #? then count all other # in line
    
grid_of_idx_locations = []

for line in tree_grid:
    line_holder = []
    for idx, tree in enumerate(line):

        if tree == "#":
            line_holder.append(idx)

    grid_of_idx_locations.append(line_holder)

##then go through the grid of idx locations, for each line find the difference between that item and every other item
##does something exist below it?

for row_idx, line in enumerate(grid_of_idx_locations):
    #row_idx = 1, line is list of tree locations
    for idx_record_idx, tree_record in enumerate(line):
        #getting index of tree record in the line and the actual tree index

        #loop through the other items in the line

        for other_tree_idx in range(idx_record_idx+1, len(line)):
            #what is the number of where we can find the other tree?
            other_tree = line[other_tree_idx]
            #how long is the square?
            square_side_length = other_tree - tree_record

            #length doesn't overshoot
            if not (square_side_length + row_idx) >= max_row:
                #check if both trees in that line
                other_row_to_check = grid_of_idx_locations[row_idx+square_side_length]
                if other_tree in other_row_to_check and tree_record in other_row_to_check:
                    square_count += 1

print("total squares", square_count)
