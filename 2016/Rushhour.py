# coding:utf-8
#  Specifically, rush-hour traffic occurs from 07:00 (7am)
# until 10:00 (10am) in the morning and 15:00 (3pm) until 19:00 (7pm) in the afternoon. During
# rush-hour traffic, her speed is reduced by half.
def get_time(start,min_):
    
    if start<7 and min_<30:
        # before
        x=start-7
        xx=min_-0
        if xx<0:
            x-=1
            xx-=60
        a=2*(20-x)+x
        b=2*(20-xx)+xx
        a%=24
        if b>60:
            a+=1
            b%=60
        while True:
            if b<0:
                a-=1
                b=60-b
            else:
                break
        return a,b
    else:
        y1=7-start
        y2=