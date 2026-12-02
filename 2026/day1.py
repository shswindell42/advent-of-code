import math
from collections import defaultdict

id_counts = defaultdict(int)
with open('day1.txt', 'r') as f:
	for id_raw in f.readlines():
		id = int(id_raw.strip())
		id_counts[id] = id_counts[id] + 1

top = sorted(id_counts.keys(), key=lambda k: id_counts[k], reverse=False)

print(math.prod(top[:3]))