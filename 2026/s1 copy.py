a=int(input())
b=int(input())
k=int(input())
t=int(input())

d=abs(a-b)
j=d//k

x=set()
for j in range(j-5 if t==1 else 0,j+5):
    p=k*j
    ji=j+abs(p-d)
    x.add(ji)
    x.add(ji+2)

# j+abs(j*k-d)

x=list(x)
x.sort()
if t==1:
    print(x[0])
if t==2:
    print(x[1])