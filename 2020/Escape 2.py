x=int(input())
y=int(input())
obj=[]
visited=[]
class YES(BaseException):
    pass
class NO(YES):
    pass
def findfactor(num):
    result=[]
    for a in range(0,num+1):
        for b in range(0,num+1):
            if a*b==num and a<x+1 and b<y+1 and ((a,b) not in visited)  :#
                result.append((a,b))
    return result
def find_way_out(array,xx=0,yy=0):
    global obj
    obj=[(0,0)]
    visited=[(0,0)]
    for xx,yy in obj:
        value=array[xx][yy]
        obj+=findfactor(value)
        visited+=findfactor(value)
        if value==x*y:
            raise YES("Yes")
    raise NO("NO")
if __name__ == "__main__":
    a=[]
    for i in range(x):
        inpt=[int(i) for i in input().split()]
        a.append(inpt)
    try:
        find_way_out(a)
    except YES:
        print("yes")
    except NO:
        print("no")
    except BaseException as e:
        print(f"Error: {e}")