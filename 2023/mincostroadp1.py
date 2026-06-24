n,m = map(int,input().split())
edges = []
for i in range(m):
    a,b,l,c = map(int,input().split())
    if l!=0:
        raise Exception("bye")
    a-=1
    b-=1
    edges.append((c,a,b))

edges.sort()

# MST with kruskal

djs = list(range(n))
def djs_parent(x):
    if djs[x]!=x:
        djs[x] = djs_parent(djs[x])
    return djs[x]
def djs_join(x,y):
    x = djs_parent(x)
    y = djs_parent(y)
    djs[x] = y
def djs_same(x,y):
    return djs_parent(x)==djs_parent(y)

ans = 0
for c,a,b in edges:
    if not djs_same(a,b):
        djs_join(a,b)
        ans+=c

print(ans)