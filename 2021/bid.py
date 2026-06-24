n=int(input())
bigName=""
bigNum=float("-inf")
for _ in range(n):
    name=input()
    size=int(input())
    if size>bigNum:
        bigNum=size
        bigName=name
print(bigName)