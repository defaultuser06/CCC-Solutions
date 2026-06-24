a=int(input())
b=int(input())
k=int(input())
t=int(input())

d=abs(a-b)
j=d//k

x=set()
for i in range(-2,3):
    p=k*(j+i)
    ji=j+i+abs(p-d)
    x.add(ji)
    x.add(ji+2)
# if k==2:
#     x.add(j0+1)
#     x.add(j1+1)
#     x.add(j2+1)
x=list(x)
x.sort()
# print(x)
if t==1:
    print(x[0])
if t==2:
    print(x[1])