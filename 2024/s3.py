from sys import exit

n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))

segments = [] # (start,end)

for i,c1,c2 in zip(range(n),a,b):
    if len(segments):
        ls,le = segments[-1]
    else:
        ls,le = -99,-99
    if c1!=c2: # mismatch segment (MUST BE SAME LETTER)
        if le==i-1 and b[i]==b[le]:
            segments[-1] = (ls,i)
        else:
            segments.append((i,i))

# must replace L to R with V to match end
ansl = []
for l,r in segments:
    # number must be at left or right
    target = b[l]
    ans = (l-1>=0 and a[l-1]==target) or (r+1<n and a[r+1]==target)
    if not ans:
        print("NO")
        exit()
    ansl.append((l-1>=0 and a[l-1]==target))

for i,s1,s2 in zip(range(n),segments,segments[1:]):
    # next to eachother
    if ansl[i]==False and ansl[i+1]==True and s1[1]+1==s2[0]:
        print("NO")
        exit()
    # if ansl[i]==True and ansl[i+1]==True and s1[1]+1==s2[0]: # must be second before first
        # raise RuntimeError("i give up")

print("YES")
print(len(segments))

left = []
right = []

for i in range(len(segments)):
    l,r = segments[i]
    letter = ["L","R"][ansl[i]]
    if ansl[i]:
        l-=1
    else:
        r+=1
    if ansl[i]:
        right.append((l,r))
    else:
        left.append((l,r))
    
for x1,x2 in right[::-1]:
    print(f"R {x1} {x2}")
for x1,x2 in left:
    print(f"L {x1} {x2}")

# problem: there may be dependencies

# for any two pairs you cannot have overlapping with inner directions

# 10
# 0 1 2 3 6 5 6 7 8 9
# 0 1 2 2 2 6 6 6 6 6