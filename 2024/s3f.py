n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))

j = 0
left = []
right = []
for i in range(n):
    while j<n and a[i]==b[j]:
        j+=1
    print(i,j)