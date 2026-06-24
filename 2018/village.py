neighborhoods = []
for _ in range(int(input())):
    neighborhoods.append(int(input()))

neighborhoods.sort()

minsize = 99999999999

for nn,pos in enumerate(neighborhoods[1:-1],1):
    lp = neighborhoods[nn-1]
    rp = neighborhoods[nn+1]
    size = (pos-lp)/2+(rp-pos)/2
    minsize = min(size,minsize)

print(minsize)