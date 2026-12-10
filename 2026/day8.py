

input = [
    'Seed: abcde',
    'Password start: 60',
    'Password length: 8',
]

# with open("day8.txt", "r") as f:
#     input = f.readlines()

seed = input[0].split(':')[1].strip()
start = int(input[1].split(':')[1].strip())
length = int(input[2].split(':')[1].strip())

print("===PART 1===")
code = seed
step = 0
while len(code) < start + length:
    extract = code[step:(step*2)+1]
    extract_reversed = extract[::-1]
    code = code + extract_reversed
    step = step + 1

password = code[start-1:start+length-1]
print(password)

