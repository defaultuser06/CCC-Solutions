n,m,q = map(int,input().split())
# M colors
# N pens
colp = [[] for _ in range(m)]
for i in range(n):
    c,p = map(int,input().split())
    colp[c-1].append(p)

total = 0
minpt = float("inf")
maxsecpt = 0

for col,a in enumerate(colp):
    # the color {col} has prettiness {a}
    # For each color, select the pen with highest prettiness
    mxv = max(a)
    total+=max(a)
    minpt = min(minpt,mxv) # Minimum of all maximums per color
    
    if len(a)>=2:
        # second prettiest
        ht = True
        for x in a:
            if x==mxv and ht: # exclude exactly one #1 because if second marker with same prettiness
                ht = False
            else:
                maxsecpt = max(maxsecpt,x)
if maxsecpt>minpt:
    print(total-minpt+maxsecpt) # Replace the worst color with a pen from different color
else:
    print(total) # Do not change pen color

# subtask 2: there will be only one color
for i in range(q):
    # change pen 
    op,i,x = map(int,input().split())
    if op==1: # no color to change to
        print(total)
    if op==2:
        # change prettiness
        print(max(total,x))