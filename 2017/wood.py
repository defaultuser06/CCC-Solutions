def wood(wood):
    d={}
    for i in range(len(wood)):
        for j in range(len(wood)-i-1):
            item=wood[i]+wood[i+j+1]
            if not d.get(item):
                d[item]=0
            d[item]+=1
    m=max(d.values())
    c=0
    for i in d.values():
        if i==m:
            c+=1
    return m,c
input()
l=list(map(lambda i:int(i),input().split(" ")))
print(*wood(l))
