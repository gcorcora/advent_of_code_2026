#advent_of_code_day1_2026.py

from pathlib import Path 
from collections import Counter
import math

container_ids = Path("aoc_day1_input.txt").read_text(encoding ="utf-8").splitlines()

container_ids = [int(x) for x in container_ids]

container_id_counter = Counter(container_ids)

print(container_id_counter)

most_common = container_id_counter.most_common(3)

top_three = [i[0] for i in most_common]

total = math.prod(top_three)

print("most common total:", total)

least_common = container_id_counter.most_common()[:-4:-1]

print(least_common)

bottom_three = [i[0] for i in least_common]

least_total = math.prod(bottom_three)

print("least common total:", least_total)
