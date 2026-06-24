import sys

room = []
nmap = {}
visited = {}

n = int(input())
m = int(input())

for x in range(n):
    row = [int(i) for i in sys.stdin.readline().strip().split(" ")]
    for y,val in enumerate(row):
        if nmap.get(val) == None:
            nmap[val] = [(x+1,y+1)]
        else:
            nmap[val].append((x+1,y+1))
    room.append(row)

queue = [(n,m)]
while queue:
    current = queue.pop()
    x,y = current
    if current == (1,1):
        print("yes",nmap)
        sys.exit(0)
    if visited.get(current,False):
        continue # cannot infinitely loop
    visited[current] = True
    for i in nmap.get(x*y,[]):
        queue.append(i)

print("no")