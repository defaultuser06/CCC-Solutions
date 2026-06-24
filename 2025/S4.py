import heapq

n,m = map(int,input().split())
adj = [[] for _ in range(n)]
for i in range(m):
    a,b,c = map(int,input().split())
    adj[a-1].append((b-1,i,c))
    adj[b-1].append((a-1,i,c))

adjTN = [[] for _ in range(m)]
dist = [float("inf")]*m
destun = []
q = []
for i in range(n):
    # i is room
    for t1b,t1i,t1c in adj[i]:
        # print(f"From {i} to {t1b} temp {t1c} id {t1i}")
        for t2b,t2i,t2c in adj[i]:
            if t1i!=t2i: # Can go from tunnel to 
                adjTN[t1i].append((t2i,abs(t1c-t2c)))
                adjTN[t2i].append((t1i,abs(t1c-t2c)))
        if i==0: # tunnel is connected to room 1
            dist[i]=t1c # initial temperature
            heapq.heappush(q,(t1c,i))
        if i==n-1:
            destun.append(t1i) # target tunnel
# print(q)
# print(destun)

while q:
    dst,cur = heapq.heappop(q)
    if dist[cur]<dst:
        continue
    for nxt,cst in adjTN[cur]:
        if dst+cst<dist[nxt]:
            dist[nxt]=dst+cst
            heapq.heappush(q,(dist[nxt],nxt))

# print(dist)
ans = float("inf")
for end in destun:
    ans=min(ans,dist[end])
print(ans)