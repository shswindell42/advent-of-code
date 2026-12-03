colors = "roygbv"

def calc_distance(start: str, to: str) -> int:
    to_index = colors.index(to)
    from_index = colors.index(start)

    if from_index > to_index:
        distance = len(colors[from_index:]) + to_index
    elif from_index == to_index:
        distance = len(colors)
    else:
        distance = (to_index - from_index)

    return distance

with open("day2.txt", "r") as f:
    path = f.readline().strip()

print("===PART 1===")
total_distance = 0
current_position = "r"
for step in path:
    distance = calc_distance(current_position, step)
    total_distance = total_distance + distance
    current_position = step

print(total_distance)


print("===PART 2===")

options = list(path)
current_position = "r"
total_distance = 0
while options:
    distance, best_option = max(
        ((calc_distance(current_position, o), o) for o in options),
        key=lambda s: s[0],
    )
    total_distance = total_distance + distance

    options.remove(best_option)
    current_position = best_option

print(total_distance)
