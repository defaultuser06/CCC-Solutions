queue=[]
ways=[[1, 2], [1, -2], [-1, 2], [-1, -2], [2, 1], [2, -1], [-2, 1], [-2, -1]]
d=[]
for i in range(8):
    d.append([99]*8)
print(d)
def dfs(m,n,p,q):
    d[m][n]=0
    queue=[[m,n]]  
    for i in queue:
        if i==[p,q]:
            return d[i[0]][i[1]] 
        else:
            for j in ways:
                Nx=i[0]+j[0]
                Ny=i[1]+j[1]
                if 0<=Nx<8 and 0<=Ny<8 and ([Nx,Ny] not in queue):
                    queue.append([Nx,Ny])
                    d[Nx][Ny]=d[i[0]][i[1]]+1
                       
print(dfs(4,2,7,5))