
with open("day3.txt", "r") as f:
    map = [
        l.strip()
        for l in f.readlines()
    ]

map_height = len(map)
map_width = len(map[0])
square_count = 0
for y, line in enumerate(map):
    for x, c in enumerate(line):
        if c == "#":
            for length in range(1, map_width - x):
                top_right = (y, x + length)
                bottom_left = (y + length, x)
                bottom_right = (y + length, x + length)

                if y + length >= map_height:
                    break

                if (map[top_right[0]][top_right[1]] == "#"
                    and map[bottom_left[0]][bottom_left[1]] == "#"
                    and map[bottom_right[0]][bottom_right[1]] == "#"):
                    square_count = square_count + 1

print("===PART 1===")
print(square_count)

rotated_square_count = square_count
for y, line in enumerate(map):
    for x, c in enumerate(line):
        if c == "#":
            for x_length in range(1, map_width - x):
                for y_length in range(1, map_height - y):
                    top_right = (y + y_length, x + x_length)
                    bottom_left = (y + x_length, x - y_length)
                    bottom_right = (bottom_left[0] + y_length, bottom_left[1] + x_length)

                    if (0 <= top_right[0] < map_height
                        and 0 <= top_right[1] < map_width
                        and 0 <= bottom_left[0] < map_height
                        and 0 <= bottom_left[1] < map_width
                        and 0 <= bottom_right[0] < map_height
                        and 0 <= bottom_right[1] < map_width
                        and map[top_right[0]][top_right[1]] == "#"
                        and map[bottom_left[0]][bottom_left[1]] == "#"
                        and map[bottom_right[0]][bottom_right[1]] == "#"):
                            rotated_square_count = rotated_square_count + 1

print("===PART 2===")
print(rotated_square_count)
