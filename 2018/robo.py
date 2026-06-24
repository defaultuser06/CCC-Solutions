from collections import deque


L,R,U,D,CAMERA,EMPTY,START,WALL = "L","R","U","D","C",".","S","W"

h,w = [int(i) for i in input().split()]

grid = [list(input()) for _ in range(h)]

dp = [[-1]*w]*h
startx,starty = 0,0

cameraseen = {}

def coord(grid,x,y):
    return grid[y][x]  # readability

for y,row in enumerate(grid):
    for x,cell in enumerate(row):
        if cell==START:
            startx,starty = y,x
        if cell==CAMERA:
            for yc in range(y-1, -1,-1):
                if coord(grid,x,yc) == WALL:
                    break
                if coord(grid, x, yc) in "UDLR":
                    continue
                cameraseen[(x, yc)] = None
            for yc in range(y+1, h, 1):
                if coord(grid, x, yc) == WALL:
                    break
                if coord(grid, x, yc) in "UDLR":
                    continue
                cameraseen[(x, yc)] = None
            for xc in range(x-1, -1, -1):
                if coord(grid, xc, y) == WALL:
                    break
                if coord(grid, xc, y) in "UDLR":
                    continue
                cameraseen[(xc, y)] = None
            for xc in range(x+1, w, 1):
                if coord(grid, xc, y) == WALL:
                    break
                if coord(grid,xc,y) in "UDLR":
                    continue
                cameraseen[(xc, y)] = None

xadd = {U:0,D:0,L:-1,R:1}
yadd = {U:-1,D:1,L:0,R:0}

queue = deque([(starty,startx,0)])
convqueue = deque([])

visited = {}

def printstate():
    print(visited,queue,convqueue)
    for x in range(h):
        for y in range(w):
            if (y,x) in cameraseen and coord(grid,y,x)==EMPTY:
                print("\x1b[31m",end="")
            if list(filter(lambda p:p[1]==x and p[0]==y,queue)):
                print("\x1b[32m",end="")
            if list(filter(lambda p: p[1] == x and p[0] == y, convqueue)):
                print("\x1b[34m",end="")
            print(grid[x][y],end=" \x1b[37m")
        print()

WALK = 0
CONVEYER = 1

def placequeue(x,y,s):
    if x < 0 or x >= w or y < 0 or y >= h or coord(grid, x, y) == WALL or (x, y) in visited or (x, y) in cameraseen:
        return
    elif coord(grid,x,y)==EMPTY:
        queue.append((x,y,s+1)) # walk unless exited from cv belt
        visited[(x,y)] = s+1
    elif coord(grid,x,y) in "ULDR":
        convqueue.append((x,y,s)) # move
        visited[(x,y)] = s


while queue or convqueue:
    # printstate()
    x,y,steps = convqueue.popleft() if convqueue else queue.popleft() # conveyers prioritized (since they take no steps)
    if (x, y) in cameraseen:
        break

    if coord(grid,x,y) in "UDLR": # conveyer
        placequeue(xadd[coord(grid, x, y)]+x, yadd[coord(grid, x, y)]+y,steps) # conveyors don't take steps, we want conveyers to reach a point first
        continue

    placequeue(x+1,y,steps)
    placequeue(x-1,y,steps)
    placequeue(x,y+1,steps)
    placequeue(x,y-1,steps)

for y in range(h):
    for x in range(w):
        if coord(grid,x,y) == EMPTY:
            print(visited.get((x,y),-1))