FIND_SMALLEST=1
FIND_GREATEST=2
def bike(dom,peg,mode):
    result=[]
    if mode==FIND_SMALLEST:
        for _ in range(len(dom)):
            x=min(dom)
            y=min(peg)
            dom.remove(x)
            peg.remove(y)
            result.append(max(x,y))
    if mode==FIND_GREATEST:
        for _ in range(len(dom)):
            x=max(dom)
            y=min(peg)
            dom.remove(x)
            peg.remove(y)
            result.append(max(x,y))
    return result
mode=int(input())
input() # useless
dom=[*map(lambda i:int(i),input().split(" "))]
peg=[int(i) for i in input().split(" ")]
i=bike(dom,peg,mode)
print(sum(i))
