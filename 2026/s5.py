t=int(input())
for _ in range(t):
    n,m,k,r,c=map(int,input().split())
    if k==n*m:
        print((n-2)*(m-2)-min(r-1,c-1,n-r,m-c))
    else:
        ans=0
        for x1 in range(0,r):
            for y1 in range(0,c):
                for x2 in range(r,n):
                    for y2 in range(c,m):
                        p=min(r-1-x1,c-1-y1,x2-r,y2-c)
                        req=(x2-x1+1)*2+(y2-y1+1)*2-4+p
                        if req<=k:
                            ans=max(ans,(x2-x1-1)*(y2-y1-1)-p)
        print(ans)