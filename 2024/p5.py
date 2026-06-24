from collections import deque


r = int(input())
c = int(input())
patch = [list(input()) for _ in range(r)]
rs = int(input())
cs = int(input())
harvest = 0

queue = deque([(rs,cs)])
while queue:
    x,y = queue.popleft()
    # print(f"at {x} {y}")
    # print(*patch,sep="\n")
    if patch[x][y]=='*': # wtf
        continue
    harvest+={"L":10,"M":5,"S":1}[patch[x][y]]
    patch[x][y] = "*"
    for xs,ys in ((1,0),(0,1),(-1,0),(0,-1)):
        if x+xs<r and x+xs>=0 and y+ys<c and y+ys>=0 and patch[x+xs][y+ys] != "*":
            queue.append((x+xs,y+ys))

print(harvest)