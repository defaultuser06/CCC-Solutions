from sys import setrecursionlimit
setrecursionlimit(0x7fffffff)

n,m = map(int,input().split())
roads = []
adj = [[] for _ in range(n)]
for i in range(m):
    a,b = map(int,input().split())
    a-=1;b-=1
    adj[a].append(b)
    adj[b].append(a)
    roads.append((min(a,b),max(a,b)))

visited = [False]*n
stack = []
color = {}
def dfs(node):
    global color
    stack.append(node)
    visited[node]=True
    if len(stack)>1:
        color[(min(node,stack[-2]),max(node,stack[-2]))]=["R","B"][len(stack)%2]
    for dest in adj[node]:
        if not visited[dest]:
            dfs(dest)
    stack.pop()

for i in range(n):
    if not visited[i]:
        dfs(i)

for a,b in roads:
    print(color.get((min(a,b),max(a,b)),"G"),end="")
print()