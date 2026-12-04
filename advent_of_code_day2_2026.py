#advent_of_code_day2_2026.py
from pathlib import Path
from collections import Counter

robot_instructions = Path("aoc_day2_input.txt").read_text(encoding="utf-8")

robot_instructions = list(robot_instructions)

def distance_calculator(current_position, color_string, instructions):

    ##treat as a stack?
    #track total distance
    total_distance = 0

    #dict of distances
    distances_dict = {}

    for char in color_string:
        distances_dict[char] = {}

    for item in distances_dict:
        for char in color_string:
            if item == char:
                distances_dict[item][char] = 6
            else:
                #distance between colors
                if color_string.index(item) > color_string.index(char):
                    distances_dict[item][char] = 6 - (color_string.index(item) - color_string.index(char))
                else:
                    distances_dict[item][char] = color_string.index(char) - color_string.index(item)


    for item in instructions:
        #add to total distance
        total_distance += distances_dict[current_position][item]

        #update current position
        current_position = item

    return total_distance

##start at red waypoint
##track current position
current_position = "r"

color_string = "roygbv"

part_1_distance = distance_calculator(current_position, color_string, robot_instructions)

print("part one answer:", part_1_distance)



##part 2

#rearrange colors so robot move as far as possible

#instead of rearranging, why not count all the rs? etc.etc.
instruction_counter = Counter(robot_instructions)

current_position = "r"

sorted_instructions = []

"roygbv"
#could turn into comprehension
for char in "rvbgyo":
    sorted_instructions.extend([char]*instruction_counter[char])

if len(sorted_instructions) == len(robot_instructions):
    print("sorted instructions match original length")

part_two_distance = distance_calculator(current_position, color_string, sorted_instructions)

print(sorted_instructions)

print("part two answer:", part_two_distance)

