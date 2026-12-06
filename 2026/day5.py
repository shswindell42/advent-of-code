from itertools import product


# each button action takes a display value and the operation, the new display is returned
def append(display: int, op: str) -> int:
    if display == 0:
        return int(op)
    else:
        return display * 10 + int(op)

def mul(display: int, op: str) -> int:
    return display * int(op[1:])

def div(display: int, op: str) -> int:
    return display // int(op[1:])

def replace(display: int, op: str) -> int:
    prev, to = op.split("->")
    return int(str(display).replace(prev, to))

def oct(display: int, op: str) -> int:
    return int(format(display, 'o'))

def backspace(display: int) -> int:
    return display // 10

def apply_op(display: int, op: str) -> int:
    if op.isdigit():
        display = append(display, op)
    elif '*' in op:
        display = mul(display, op)
    elif '/' in op:
        display = div(display, op)
    elif '->' in op:
        display = replace(display, op)
    elif op == 'oct':
        display = oct(display, op)
    elif op == 'bksp':
        display = backspace(display)

    return display

buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"

with open("day5.txt", "r") as f:
    buttons = f.readline()

button_list = [
    button.removeprefix('[').removesuffix(']')
    for button in buttons.split()
]

print("===PART 1===")

results = {}
for c in range(3):
    for presses in product(button_list, repeat=c+1):
        display = 0
        for op in presses:
            display = apply_op(display, op)
        # print(f"{presses} -> {display}")
        results[display] = presses

print(sum(results.keys()))


print("===PART 2===")

queue = [
    (0, button) # display, op
    for button in button_list
]

found_digits = set()
while queue:
    display, op = queue.pop(0) # pull from front of list
    new_display = apply_op(display, op)
    
    if (len(str(new_display)) <= 4
        and new_display not in found_digits):
        found_digits.add(new_display)
        queue.extend([
            (new_display, button)
            for button in button_list
        ])

print(sum(list(found_digits)))
