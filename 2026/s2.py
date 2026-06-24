import heapq
import bisect

n=int(input())
l=int(input())
q=int(input())
events=[]
for i in range(l):
    c,s=map(int,input().split())
    heapq.heappush(events,(max(1,c-s),-1))
    heapq.heappush(events,(min(n,c+s),1))

x=0
ranges=[]
rangebegin=0
while events:
    pos,m=heapq.heappop(events)
    m=-m
    if x==0:
        rangebegin=pos
    x+=m
    if x==0:
        ranges.append((rangebegin,pos))

for i in range(q):
    x=int(input())
    p=bisect.bisect_right(ranges,(x,999999))-1
    if p<0:
        print("N")
        continue
    b,e=ranges[p]
    if b<=x and x<=e:
        print("Y")
    else:
        print("N")