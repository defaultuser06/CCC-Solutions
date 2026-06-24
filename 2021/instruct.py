prev=''
while True:
    x=input()
    if x=="99999":
        break
    n=(int(x[0])+int(x[1]))
    if n%2==0:
        if n!=0:
            print(f"right {x[2:]}")
            prev="right"
        else:
            print(f"{prev} {x[2:]}")
    else:
        print(f"left {x[2:]}")
        prev="left"