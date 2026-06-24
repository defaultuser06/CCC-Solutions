import heapq
n,m = map(int,input().split())
adj = [[] for _ in range(n)]
for i in range(m):
    a,b,d = map(int,input().split())
    a-=1
    b-=1
    adj[a].append((b,d))
    adj[b].append((a,d))

queue = [(0,0)]
dist = [-1]*n
dist[0] = 0
while queue:
    d,node = heapq.heappop(queue)
    for dest,jump in adj[node]:
        if dist[dest]==-1 or dist[dest]>dist[node]+jump:
            dist[dest] = dist[node]+jump
            heapq.heappush(queue,(dist[dest],dest))
print(*dist,sep="\n")