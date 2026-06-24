hf = False
vf = False

instructions = input()
for i in instructions:
    if i=="H":
        hf = not hf
    if i=="V":
        vf = not vf

grid = [
    [1, 2],
    [3, 4]
]

if vf:
    grid[0][0],grid[0][1],grid[1][0],grid[1][1] = grid[0][1],grid[0][0],grid[1][1],grid[1][0]
if hf:
    grid[0],grid[1] = grid[1], grid[0]

for row in grid:
    print(" ".join([str(i) for i in row]))