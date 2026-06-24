NUMBER = 0
MISSING = 1

class Cell:
    status = NUMBER
    num = 0
    combinations = []
    a = 0
    d = 0
    def __init__(self,status,val):
        self.status = status
        if status==NUMBER:
            self.num = val
        if status==MISSING:
            self.combinations = val
    def FromCell(v):
        if v == "X":
            return Cell(MISSING,[])
        else:
            return Cell(NUMBER,int(v))
    def __repr__(self) -> str:
        return str(int(self.num) if self.status==NUMBER else "X")

grid = []
for i in range(3):
    grid.append([Cell.FromCell(i) for i in input().split()])

def pattern(row, *pat):
    for n, pat in zip(row, pat):
        if n.status != pat:
            return False
    return True

missing = {}
existing = []

for x in range(3):
    for y in range(3):
        if grid[x][y].status == MISSING:
            missing[(x,y)] = None
        else:
            existing.append((x,y))


if (len(missing)==7): # 2 given
    ax,ay = existing[0]
    bx,by = existing[1]
    if (abs(ay-by)==1):
        # x axis close
        for i in grid[ax]:
            i.status = NUMBER
            i.num = grid[ax][ay].num
        for i in grid[bx]:
            i.status = NUMBER
            i.num = grid[bx][by].num
        for y in range(3):
            row = [grid[0][y], grid[1][y], grid[2][y]]
            if pattern(row, MISSING, NUMBER, NUMBER):
                grid[0][y] = Cell(NUMBER, row[1].num-row[2].num+row[1].num)
            if pattern(row, NUMBER, MISSING, NUMBER):
                grid[1][y] = Cell(NUMBER, row[0].num+(row[2].num-row[0].num)/2)
            if pattern(row, NUMBER, NUMBER, MISSING):
                grid[2][y] = Cell(NUMBER, 2*(row[1].num-row[0].num)+row[0].num)
    elif (abs(ax-bx) == 1):
        # y axis close
        for g in range(3):
            i = grid[ax][g]
            i.status = NUMBER
            i.num = grid[ax][ay].num
        for g in range(3):
            i = grid[ay][g]
            i.status = NUMBER
            i.num = grid[bx][by].num
        for row in grid:
            if pattern(row, MISSING, NUMBER, NUMBER):
                row[0] = Cell(NUMBER, row[1].num-row[2].num+row[1].num)
            if pattern(row, NUMBER, MISSING, NUMBER):
                row[1] = Cell(NUMBER, row[0].num+(row[2].num-row[0].num)/2)
            if pattern(row, NUMBER, NUMBER, MISSING):
                row[2] = Cell(NUMBER, 2*(row[1].num-row[0].num)+row[0].num)
    else:
        # far end
        for i in grid[ax]:
            i.status = NUMBER
            i.num = grid[ax][ay].num
        for i in grid[bx]:
            i.status = NUMBER
            i.num = grid[bx][by].num
        for y in range(3):
            row = [grid[0][y], grid[1][y], grid[2][y]]
            if pattern(row, MISSING, NUMBER, NUMBER):
                grid[0][y] = Cell(NUMBER, row[1].num-row[2].num+row[1].num)
            if pattern(row, NUMBER, MISSING, NUMBER):
                grid[1][y] = Cell(NUMBER, row[0].num+(row[2].num-row[0].num)/2)
            if pattern(row, NUMBER, NUMBER, MISSING):
                grid[2][y] = Cell(NUMBER, 2*(row[1].num-row[0].num)+row[0].num)
    missing = {}


if (len(missing) == 8):  # 1 given
    ex,ey = existing[0]
    for x in range(3):
        for y in range(3):
            grid[x][y].num = grid[ex][ey].num
            grid[x][y].status = NUMBER
    missing = {}


for x, row in enumerate(grid):
    if pattern(row,MISSING,NUMBER,NUMBER):
        row[0] = Cell(NUMBER,row[1].num-row[2].num+row[1].num)
        del missing[(x,0)]
    if pattern(row,NUMBER,MISSING,NUMBER):
        row[1] = Cell(NUMBER,row[0].num+(row[2].num-row[0].num)/2)
        del missing[(x,1)]
    if pattern(row, NUMBER, NUMBER, MISSING):
        row[2] = Cell(NUMBER,2*(row[1].num-row[0].num)+row[0].num)
        del missing[(x,2)]

for y in range(3):
    row = [grid[0][y], grid[1][y], grid[2][y]]
    if pattern(row, MISSING, NUMBER, NUMBER):
        grid[0][y] = Cell(NUMBER, row[1].num-row[2].num+row[1].num)
        del missing[(0,y)]
    if pattern(row, NUMBER, MISSING, NUMBER):
        grid[1][y] = Cell(NUMBER, row[0].num+(row[2].num-row[0].num)/2)
        del missing[(1, y)]
    if pattern(row, NUMBER, NUMBER, MISSING):
        grid[2][y] = Cell(NUMBER, 2*(row[1].num-row[0].num)+row[0].num)
        del missing[(2, y)]

def gensequence(n,start,end,cmd,passed=[]):
    try:
        if n==0:
            cmd(passed)
            return
        for i in range(start,end+1):
            gensequence(n-1,start,end,cmd,passed+[i])
    except CancelSequencing:
        if passed==[]: return
        raise CancelSequencing()

# Filled the ones with 2 X

def verify(x,y):
    global grid
    # horizontal check
    a = grid[y][0].num
    d = grid[y][1].num-a
    if not a+2*d==grid[y][2].num: return False

    # vertical check
    a = grid[0][x].num
    d = grid[1][x].num-a
    if not a+2*d == grid[2][x].num: return False
    return True

class CancelSequencing(Exception):pass

def fillTry(combs):
    tvf = []
    for idx, pos in enumerate(missing):
        x,y = pos
        grid[x][y] = Cell(NUMBER,combs[idx])
        tvf.append((x,y))
    for pos in range(3):
        if not verify(pos,pos):
            return
    raise CancelSequencing()

gensequence(len(missing),-10,10,fillTry)

for row in grid:
    print(*row)