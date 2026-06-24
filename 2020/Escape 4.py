x=int(input())
y=int(input())
stack=[]
visited=[]
def findfactor(num):
    for a in range(1,num+1):
        b=num/a
        if int(b)==b and a<=x and b<=y and ((a-1,b-1) not in visited)  :#
            yield (a-1,int(b-1))
def find_way_out(array,_x=0,_y=0):
    global stack,visited
    stack.append((0,0))
    visited.append((0,0))
    for _x,_y in stack:
        print(len(stack))
        visited.append((_x,_y))
        if array[_x][_y]==x*y:
            print('yes')
            return
        else:
            stack.extend(findfactor(array[_x][_y]))
    print('no')

array=[]
for _ in range(x):
    xx=[int(i) for i in input().split()]
    array.append(xx)
find_way_out(array)