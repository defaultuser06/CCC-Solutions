from itertools import chain
row=int(input())
col=int(input())
n=int(input())
commands=[]
class Command:
    def __init__(self,n,t) -> None:
        self.num=n
        self.type=t
for _ in range(n):
    x=input()
    commands.append(Command(int(x[2:])-1,x[0]))
grid=[[0]*col for _ in range(row)]
# grid=[[0].copy()*col].copy()*row #! For some reason this does not work, but python says the two lists are the same. 
for c in commands:
    if c.type=="R":
        for i in range(len(grid[0])):
            if grid[c.num][i]==0:
                grid[c.num][i]=1
            else:
                grid[c.num][i]=0
    else:
        for i in range(len(grid)):
            grid[i][c.num]=not grid[i][c.num]
ct=0
for i in chain(*grid):
    if i==1:
        ct+=1
print(ct)