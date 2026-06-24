flip=input()
flip_list=[[1,2],[3,4]]
def flip_ver():
    flip_list[0][0],flip_list[0][1]=flip_list[0][1],flip_list[0][0]
    flip_list[1][1],flip_list[1][0]=flip_list[1][0],flip_list[1][1]                                                                                
def flip_hor():
    flip_list[0],flip_list[1]=flip_list[1],flip_list[0]
def get_flip(command):
    if command=="H" or command=="h":
        flip_hor()
    elif command=="V" or command=="v":
        flip_ver()
    else:
        print(f"Invalid command: {command}")
        exit(1)
for flipcommand in flip:
    get_flip(flipcommand)
for x1,x2 in flip_list:
    print(x1,x2)
