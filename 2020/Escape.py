x=int(input("Width: "))
y=int(input("Height: "))
obj=[]
visited=[]
def findfactor(num):
    result=[]
    for a in range(0,num+1):
        for b in range(0,num+1):
            if a*b==num and a<x+1 and b<y+1 and ((a,b) not in visited)  :#
                result.append((a,b))
    return result
def find_way_out(array,_x=0,_y=0):
    global obj,visited
    obj.append((0,0))
    visited.append((0,0))
    for _x,_y in obj:  
        if array[_x][_y]==x*y:
            print('yes')
            return
        else:
            obj+=findfactor(array[_x][_y])
            visited+=findfactor(array[_x][_y])
    print('no')

if __name__ == "__main__":
    array=[]
    for _ in range(x):
        xx=[int(i) for i in input(f"Row {_}: ").split()]
        array.append(xx)
    print(array)
    find_way_out(array)