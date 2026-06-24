from itertools import product
queue=[]
def verify(x,y):
    if x>8 or x<0 or y>8 or y<0 or ((x,y) in queue):
        return False
    return True
steps=[]
for i in range(8):
    steps.append([float("inf")]*8)
# steps=[[99]*8]*8
def knight(x,y,nx,ny):
    possibilities=list(product((1,-1),(2,-2)))+list(product((2,-2),(1,-1)))
    queue.append((x,y))
    steps[x][y]=0
    for (a,b) in queue:
        if (a,b)==(nx,ny):
            return steps[a][b]
        else:
             for aa,bb in possibilities:
                if verify(a+aa,b+bb):
                    queue.append((a+aa,b+bb))
                    steps[a+aa][b+bb]=steps[a][b]+1
    return False
arg=map(lambda i: int(i),input().split(" ")+input().split(" "))
print(knight(*arg))
