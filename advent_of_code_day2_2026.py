#advent_of_code_day2_2026.py
from pathlib import Path
from collections import deque

robot_instructions = Path("aoc_day2_input.txt").read_text(encoding="utf-8")

robot_instructions = list(robot_instructions)
robot_queue = deque(robot_instructions)
##start at red waypoint
##track current position
current_position = "r"

color_string = "roygbv"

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


for item in robot_instructions:
    #add to total distance
    total_distance += distances_dict[current_position][item]

    #update current position
    current_position = item

print(total_distance)
