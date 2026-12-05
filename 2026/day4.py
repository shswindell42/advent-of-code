from itertools import product


def solve_with_mod(barcode: str) -> int:
    """
    attempts lengths of instructions up to length of the barcode
    it will bucket characters round robin and if two different
    characters fall into the same bucket (excluding ?) then 
    that length of instruction is not valid
    """
    for i in range(1, len(barcode) + 1):
        valid = True
        bucket = {}
        for p, c in enumerate(barcode):
            if c == "?":
                continue
            if p % i in bucket:
                if bucket[p%i] != c:
                    valid = False
                    break;
            else:
                bucket[p%i] = c
        if valid:
            return i
    return -1

def is_pattern(s: str, w: str) -> bool:
    m = 0
    while m < len(s):
        for i in range(len(w)):
            if m+i >= len(s):
                break

            if s[m+i] != w[i] and s[m+i] != '?':
                return False
        m = m + len(w)
    return True


def solve(barcode: str) -> int:
    """
    This is a slow brute force approach that tries to find
    the first minimum instruction that satisfies the barcode.

    For longer strings it does not perform... at all
    """
    colors = list(set(barcode.replace("?", "")))
    if not colors:
        colors = list("roygbv")
    for instruction_length in range(1, len(barcode) + 1):
        instruction = barcode[:instruction_length]

        if '?' in instruction:
            r_length = instruction.count("?")
            for r in product(colors, repeat=r_length):
                instruction_clean = instruction
                for i in range(len(r)):
                    instruction_clean = instruction_clean.replace("?", r[i], 1)

                # print(f"{r} -> {instruction_clean}")
                if is_pattern(barcode, instruction_clean):
                    # print(f"{instruction_clean} is the min instruction for {barcode}")
                    return instruction_length
        else:
            if is_pattern(barcode, instruction):
                # print(f"{instruction} is the min instruction for {barcode}")
                return instruction_length

    return -1

with open("day4.txt", "r") as f:
    barcodes = [
        line.strip()
        for line in f.readlines()
    ]

instruction_length_total = 0
for barcode in barcodes:
    instruction_length_total = instruction_length_total + solve_with_mod(barcode)

print("===PART 1===")
print(instruction_length_total)

print("===PART 2===")
print(solve_with_mod("".join(barcodes)))
