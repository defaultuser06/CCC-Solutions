import heapq
hull,nodes,edges = map(int,input().split())
adj = [[] for _ in range(nodes)]
for i in range(edges):
    a,b,t,h = map(int,input().split())
    a-=1
    b-=1
    adj[a].append((b,t,h))
    adj[b].append((a,t,h))

a,b = map(int,input().split())
a-=1
b-=1

time = [[float("inf")]*(hull+1) for _ in range(nodes)]
time[a][0] = 0
queue = [(0,a,0)]
while queue:
    dist,node,wear = heapq.heappop(queue)
    for dest,t,h in adj[node]:
        if wear+h<hull and dist+t<time[dest][wear+h]:
            time[dest][wear+h] = dist+t
            heapq.heappush(queue,(dist+t,dest,wear+h))

ans = min(time[b])
print(-1 if ans==float("inf") else ans)