new=[]
time=int(input())
choresDone=0
old=[int(input()) for _ in range(int(input()))]
def sort(lis):
    if len(lis)==1:
        return lis[0]
    else:
        s=lis[0]
        for i in lis:
            if s>i:
                s=i
        new.append(lis.pop(lis.index(s)))
        sort(lis)
sort(old)
for chore in new:
    if time-chore<0:
        break
    time-=chore
    choresDone+=1
print(choresDone)
