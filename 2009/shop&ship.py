import heapq

cities = int(input())
routes = int(input())
adj = [[] for _ in range(cities)]
for i in range(routes):
    a,b,c = map(int,input().split())
    adj[a-1].append((b-1,c))
    adj[b-1].append((a-1,c))

dist = [float('inf')]*cities

queue = []

k = int(input())
for i in range(k):
    c,p = map(int,input().split())
    dist[c-1] = p
    heapq.heappush(queue,(p,c-1))

f = int(input())-1

while queue:
    p,c = heapq.heappop(queue)
    if dist[c] < p:
        continue
    for dest,h in adj[c]:
        if p+h<dist[dest]:
            dist[dest] = p+h
            heapq.heappush(queue,(p+h,dest))

print(dist[f])