size = int(input())
grid = [[int(i) for i in input().split()] for _ in range(size)]

def rotate(grid): # COMPLETE MESS DO NOT READ
    return [row[::-1] for row in zip(*grid)]

def verify(grid):
    for row in grid:
        prev = float("-inf")
        for n in row:
            prev = max(prev,n)
            if prev!=n:
                return False
    return True

for rt in range(4):
    grid = rotate(grid)
    if verify(grid) and verify(zip(*grid)):
        for row in grid:
            print(*row)
        break