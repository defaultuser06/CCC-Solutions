def findshortest(book,root):
    queue=[root]
    visited=[root]
    distance={x:float("inf") for x in book}
    distance[root]=1
    smallest=float("INF")
    while queue:
        item=queue.pop(0)
        if distance[item]<smallest and not book[item]:
            smallest=distance[item]
        for newPage in book[item]:
            if newPage not in visited:
                queue.append(newPage)
                visited.append(newPage)
                distance[newPage]=distance[item]+1
    for i in distance.values():
        if i==float("INF"):
            print("N")
            print(smallest)
            return
    print("Y")
    print(smallest)
    return

dic=dict()
for i in range(1,int(input())+1):
    dic[i]=list(map(lambda x:int(x),input().split()[1:]))

findshortest(dic,1)