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

print(total)
