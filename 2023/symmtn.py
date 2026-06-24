n = int(input())
height = list(map(int,input().split()))
symScore = [[] for _ in range(n)]
for i in range(n):
    print(f"row {i}")
    row = symScore[i]
    symScore[i].append(0)
    if min(i,n-i-2)>1:
        symScore[i].append(abs(height[i-1]-height[i+1]))
    elif min(i, n-i-2)==1:
        symScore[i].append(abs(height[i-1]-height[i+1]))
        print(f"    row {i}: {row}")
        continue
    else:
        print(f"    row {i}: {row}")
        continue
    for s in range(1,min(i,n-i-2)+1):
        print(f"    single {i-s} to {i+s} sep {s} ctr {i}")
        row.append(row[-2]+abs(height[i-s]-height[i+s]))
        print(f"    double {i-s} to {i+s+1} sep {s} ctr {i}")
        row.append(row[-2]+abs(height[i-s]-height[i+s+1]))
    print(f"  row {i}: {row}")


print("0 ",end="")
for w in range(n):
    wb = float("inf")
    for l in range(n-w):
        try:
            wb = min(wb,symScore[l][w])
        except IndexError:
            pass
    print(f"{wb} ",end="")
print()