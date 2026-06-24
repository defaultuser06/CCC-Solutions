team = int(input())-1
played = int(input())
count = 0

# oh noes im gonna bruteforce <5 items how inefficient is that omg omg

versed = set()
scores = [0]*4
res = set()
state = ""
for i in range(played):
    a,b,sa,sb = map(int,input().split())
    a-=1
    b-=1
    versed.add((a,b))
    if sa>sb:
        scores[a] += 3
        state+=f"{a}:{b}A "
    elif sb>sa:
        state+=f"{a}:{b}B "
        scores[b] += 3
    else:
        state+=f"{a}:{b}T "
        scores[a] += 1
        scores[b] += 1

print("scores",scores,"vs",versed)


def recur_choose():
    global count,state
    if len(versed)==6:
        if scores[team]==max(scores) and scores.count(max(scores))==1:
            idf = (frozenset(versed),tuple(scores)) # efficiency? what is that
            if idf in res:
                return
            res.add(idf)
            count+=1
            print(versed,scores,state)
        return

    for a in range(4):
        for b in range(a+1,4):
            if (a,b) not in versed:
                versed.add((a,b))
                ols = state

                scores[a]+=3
                state+=f"{a}:{b}A "
                recur_choose()
                state = ols
                scores[a]-=3

                scores[b]+=3
                state+=f"{a}:{b}B "
                recur_choose()
                state = ols
                scores[b]-=3

                scores[a]+=1
                scores[b]+=1
                state+=f"{a}:{b}T "
                recur_choose()
                state = ols
                scores[a]-=1
                scores[b]-=1

                versed.remove(((a,b)))


recur_choose()
print(count)