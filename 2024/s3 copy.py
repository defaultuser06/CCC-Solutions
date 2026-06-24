from sys import exit

n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))

left = []
right = []

l = 0
i = 0
for r in range(n):
    while b[l]!=b[r]:
        l+=1
    if (l==0 or b[l-1]!=b[l]) and (r==n-1 or b[r+1]!=b[r]):
        # L to R is the same
        while a[i]!=b[l]:
            i+=1
            if i==n:
                print("NO")
                exit()
        # L to R middle I
        if r>i:
            right.append((i,r))
        if l<i:
            left.append((l,i))

print("YES")
print(len(left)+len(right))
for l,r in left:
    print(f"L {l} {r}")
for l,r in reversed(right):
    print(f"R {l} {r}")