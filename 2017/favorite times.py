def check(time):
    time=f"{time}"
    seq=int(time[1])-int(time[0])
    last=int(time[0])
    for d in time[1:]:
        if int(d)-last!=seq:
            # print(f"e:{time}")
            return False
        last=int(d)
    return True
def format_(time_min):
    min_d=int(time_min)%60
    hour_d=12 if int(time_min)//60==0 else int(time_min)//60
    hour_d=hour_d%24
    if min_d<10:
        min_d=f"0{min_d}"
    r=f"{hour_d}{min_d}"
    # print(f"{hour_d}:{min_d}")
    return r
time_input=input()
times=0
for time in range(int(time_input)+1):
    if check(format_(time)):
        times+=1
print(times)
