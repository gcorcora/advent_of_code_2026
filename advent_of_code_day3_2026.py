#advent of code day3 2026
from pathlib import Path

#test tree grids, also
tree_grid = Path("aoc_day3_input.txt").read_text(encoding="utf-8").splitlines()
#tree_grid = Path("test_code.txt").read_text(encoding="utf-8").splitlines()

tree_grid = [list(line) for line in tree_grid]

part_1_square_count = 0
part_2_square_count = 0

max_row = len(tree_grid)

#encounter a #? then count all other # in line

#part 2 refactor so each location is a TUPLE

def find_tree_grid_locations(tree_grid: list) -> set:
    trees = set()

    for line_idx, line in enumerate(tree_grid):

        for tree_idx, tree in enumerate(line):

            if tree == "#":
                    trees.add((tree_idx, line_idx))


    return trees

tree_grid_set = find_tree_grid_locations(tree_grid)

##then go through the grid of idx locations, for each line find the difference between that item and every other item
##does something exist below it?

for x1_coord, y1_coord in tree_grid_set:
    for x2_coord, y2_coord in tree_grid_set:
        ##ONLY consider if 2nd coords are greater than first coords
        if (x1_coord, y1_coord) >= (x2_coord, y2_coord):
            continue

        rise = y2_coord - y1_coord
        run = x2_coord - x1_coord

        other_coords1 = (x1_coord - rise, y1_coord + run)
        other_coords2 = (x2_coord - rise, y2_coord + run)

        ### we want to make sure we don't double count, but when does that happen?
        #only count things to the RIGHT or DOWN, so like upper/lower triangular
        if (x1_coord, y1_coord) >= other_coords1 or (x1_coord, y1_coord) >= other_coords2:
            continue

        if other_coords1 in tree_grid_set and other_coords2 in tree_grid_set:
            #don't need to test x1_coord, y1_coord and x2_coord, y2_coord because obviously those are in the set
            part_2_square_count += 1

            #ONLY add to part_1 if not diag
            if rise == 0:
                part_1_square_count += 1

print("part 1 answer:", part_1_square_count)
print("part 2 answer:", part_2_square_count)