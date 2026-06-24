n = int(input())
height = list(map(int, input().split()))
best = [float("inf")]*(n+1)
best[0] = 0
for i in range(n):
    lv = 0
    for s in range(n):
        if i-s<0 or i+s>=n:
            break
        lv = lv+abs(height[i-s]-height[i+s])
        best[s*2+1] = min(best[s*2+1],lv)

for i in range(n):
    lv = 0
    for s in range(n):
        if i-s<0 or i+s+1>=n:
            break
        lv=lv+abs(height[i-s]-height[i+s+1])
        best[s*2+2] = min(best[s*2+2],lv)

print(*best[1:])