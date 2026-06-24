from math import ceil,sqrt

def isprime(num):
    if num%2==0 and num!=2:
        return False
    for i in range(2,1+ceil(sqrt(num))):
        if num%i==0:
            return False
    return True

def closestprimes(n):
    for dist in range(not n%2,n+1,2):
        n1 = n-dist
        n2 = n+dist
        if isprime(n1) and isprime(n2):
            return (n1,n2)


for _ in range(int(input())):
    print(*closestprimes(int(input())))