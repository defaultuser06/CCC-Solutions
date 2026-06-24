word = input()
h = int(input())
w = int(input())
grid = [input().split() for _ in range(h)]
count = 0

def findwordunturned(x,y,xo,yo,index,data):
    global count
    if x<0 or x>=len(grid) or y<0 or y>=len(grid[0]):
        return
    if index==len(word):
        count+=1
        print(data)
        return
    if word[index]==grid[x][y]:
        print(f"unturned {x},{y}+{xo},{yo} {word[index]}, letter = {grid[x][y]}")
        print(data)
        findwordunturned(x+xo,y+yo,xo,yo,index+1,data+[(word[index],x,y)])

directions = [(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]

def findwordturned(x,y,xo,yo,index,data):
    global count
    if x<0 or x>=len(grid) or y<0 or y>=len(grid[0]):
        return
    print(f"! {x},{y}+{xo},{yo} {word[index]}, letter = {grid[x][y]}")
    if index==len(word):
        count+=1
        print(data)
        return
    print(f"at {x},{y}+{xo},{yo} {word[index]}, letter = {grid[x][y]}")
    if word[index]==grid[x][y]:
        print(data)
        if index==len(word)-1:
            count+=1
            print(data+[(word[index],x,y)])
            return
        findwordturned(x+yo,y+xo,yo,xo,index+1,data+[(word[index],x,y)])
        nxo,nyo = directions[directions.index((xo,yo))-2]
        mxo,myo = directions[(directions.index((xo,yo))+2)%8]
        findwordunturned(x+xo,y+yo,nxo,nyo,index+1,data+[(word[index],x,y)])
        findwordunturned(x+xo,y+yo,mxo,myo,index+1,data+[(word[index],x,y)])

for x in range(len(grid)):
    for y in range(len(grid[0])):
        for xo,yo in directions:
            findwordturned(x,y,xo,yo,0,[])

print(count)