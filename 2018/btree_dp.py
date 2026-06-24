n = int(input())+1

dp = [0]+[1]*(n-1)

dpget = 0

for i in range(2,n):
    sum = 0
    for subtreecount in range(2,i+1):
        sum += dp[i//subtreecount]
        dpget+=1
    dp[i]=sum

print(dp[-1],dpget)