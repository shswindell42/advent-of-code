
from re import match


facts = [
    'A is at 10606,13707',
    'B is +17,-161 from A',
    'C is -91,+60 from D',
    'E is at 10379,13888',
    'G is +0,-0 from H',
    'SHOVEL is between F and C',
    'F is at 9960,13817',
    'D is between E and B',
]

with open("day7.txt", "r") as f:
    facts = [
        line.strip()
        for line in f.readlines()
    ]

graph = {}
for fact in facts:
    label, data = fact.split(' is ')
    graph[label] = data

def get_location(graph: dict, label: str) -> tuple[int, int]:
    data = graph[label]
    print(f"eval {data} for {label}")
    exact_match = match(r"at (\d+),(\d+)", data)
    loc = (0,0)
    if exact_match:
        loc = (int(exact_match.group(1)), int(exact_match.group(2)))
    
    offset_match = match(r"(\+?-?\d+),(\+?-?\d+) from (\w+)", data)
    if offset_match:
        ref = offset_match.group(3)
        pos = get_location(graph, ref)
        x_offset = int(offset_match.group(1))
        y_offset = int(offset_match.group(2))
        loc = (pos[0] + x_offset, pos[1] + y_offset)

    between_match = match(r"between (\w+) and (\w+)", data)
    if between_match:
        ref_a = between_match.group(1)
        ref_b = between_match.group(2)
        pos_a = get_location(graph, ref_a)
        pos_b = get_location(graph, ref_b)
        
        mid_x = (pos_a[0] + pos_b[0]) // 2
        mid_y = (pos_a[1] + pos_b[1]) // 2
        loc = (mid_x, mid_y)

    print(f"{label} is at {loc}")
    return loc

print("===PART 1===")
shovel_location = get_location(graph, "SHOVEL")
print(shovel_location)

print("===PART 2===")
x_location = get_location(graph, "X")
print(x_location)

