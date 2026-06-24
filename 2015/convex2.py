import heapq
hull,n,m = map(int,input().split())
adj = [[] for _ in range(n)]
for i in range(m):
    a,b,t,h = map(int,input().split())
    a-=1
    b-=1
    adj[a].append((b,t,h))
    adj[b].append((a,t,h))

a,b = [int(i)-1 for i in input().split()]

distance = [[float("inf")]*(hull+1) for _ in range(n)]
distance[a][0] = 0
queue = [(0,a,0)]
while queue:
    dist,node,wear = heapq.heappop(queue)
    # print(f"{node} ({dist} wear {wear})")
    for dest,t,h, in adj[node]:
        if wear+h<hull and dist+t<distance[dest][wear+h]:
            distance[dest][wear+h] = dist+t
            heapq.heappush(queue,(dist+t,dest,wear+h))

ans = min(distance[b])
print(-1 if ans==float("inf") else ans)