from math import floor,ceil


dotcount,cirsize = input().split(" ")
dotcount = int(dotcount)
cirsize = int(cirsize)
dotpos = {} # dictionary: dot number to position
circle = [[] for _ in range(cirsize)] # list of lists where i is the position and inside are the dot numbers
for dot,pos in enumerate([int(i) for i in input().split(" ")]):
    dotpos[dot] = pos
    circle[pos].append(dot)


def flip(pos):
    # return the other side position in the circle
    return (cirsize/2+pos)%cirsize

count = 0

dup = {}

# Integer: subtract one, float: floor
# for Pa in finddotsinrange(0, floorsub(flip(0)), True):
#     for Pb in finddotsinrange(dotpos[Pa],floorsub(flip(dotpos[Pa]))):
#         for Pc in finddotsinrange(floor(flip(dotpos[Pa])),ceil(flip(dotpos[Pb])),True):
#             print(f"Testing: {Pa+1}, {Pb+1}, {Pc+1}")
#             Pa,Pb,Pc = sorted((Pa,Pb,Pc))
#             if dup.get((Pa,Pb,Pc),False): # if this combination has been seen before
#                 continue
#             dup[(Pa,Pb,Pc)] = True
#             print(f"Triplet: {Pa+1} {Pb+1} {Pc+1}")
#             count+=1

def triangehasorigin(a,b,c):
    if flip(dotpos[a]) == dotpos[b]:
        return False
    if abs((10 if flip(dotpos[b]) == 0 else flip(dotpos[b])) - flip(dotpos[a])) >= cirsize/2:
        if dotpos[c]>flip(dotpos[a]) or dotpos[c]<flip(dotpos[b]):
            # print(f"{a+1} {b+1} {c+1}")
            return True

    # print(f"{a+1} {b+1} {c+1}")
    return flip(dotpos[b]) < dotpos[c] and flip(dotpos[a]) > dotpos[c]

for a in range(0,dotcount):
    for b in range(a+1,dotcount):
        for c in range(b+1,dotcount):
            a,b,c = sorted((a,b,c))
            if triangehasorigin(a,b,c):
                count+=1
                print(f"Triplet: {a+1} {b+1} {c+1}")

print(count)