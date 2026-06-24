n = int(input())
nums = [int(input()) for _ in range(n)]
count = 0
for i in range(n):
    if nums[i]==nums[(i+n//2)%n]:
        count+=1

print(count)