w,h,cw,ch,steps = [int(input()) for _ in range(5)]
v = [[False]*h for _ in range(w)]

for i in range(cw):
    for j in range(ch):
        v[i][j] = True
        v[w-i-1][j] = True
        v[i][h-j-1] = True
        v[w-i-1][h-j-1] = True

x = cw
y = 0

def is_valid(x,y):
    return x>=0 and x<w and y>=0 and y<h and not v[x][y]

def head_dir(x1,y1,x2,y2):
    global steps,x,y
    s = steps
    while steps:
        v[x][y] = True
        if is_valid(x+x1,y+y1): # attempt first direction
            x+=x1
            y+=y1
            steps-=1
        elif is_valid(x+x2,y+y2):
            x+=x2
            y+=y2
            steps-=1
        else:
            v[x][y] = True
            if s==steps: # true if no steps taken
                return True
            break
        

while steps:
    if all([
        head_dir(1,0,0,1),
        head_dir(0,1,-1,0),
        head_dir(-1,0,0,-1),
        head_dir(0,-1,1,0),
        head_dir(1,0,0,1),
        head_dir(0,1,-1,0),
        head_dir(-1,0,0,-1),
        head_dir(0,-1,1,0)
    ]):
        break
print(x+1)
print(y+1)

# bounds checking: lower >=0 upper < len
# changing direction: fill cell
# stuck: break out
