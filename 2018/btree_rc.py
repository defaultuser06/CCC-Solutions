cache = {}
getn = 0
combsn = 0
cachen = 0

def combsget(n):
    global getn,cachen
    getn+=1
    if cache.get(n):
        cachen+=1
        return cache[n]
    return combs(n)

def combs(n):
    global combsn
    combsn+=1
    if n==1:
        return 1
    sum = 0
    for subtreecount in range(2,n+1):
        sum += combsget(n//subtreecount)
    cache[n] = sum
    return sum

print(f"result: {combs(int(input()))} (requested {getn} times, calculated {combsn} times, cached {cachen} requests")