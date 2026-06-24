from collections import OrderedDict

maxminspeed = 0
timespeed = OrderedDict()
for i in range(int(input())):
    ln = [int(i) for i in input().split()]
    timespeed[ln[0]] = ln[1]

timespeedit = sorted(timespeed.items())
timespeed = OrderedDict(timespeedit)
timespeedkeys = tuple(timespeed.keys())

for idx,dt in enumerate(tuple(timespeedit)[1:],1): # skip first, lookback required
    time,pos = dt
    # idx, time, pos
    distancedif = abs(pos-timespeed[timespeedkeys[idx-1]]) # Previous time's position
    timetaken = time - timespeedkeys[idx-1] # Previous time
    maxminspeed = max(maxminspeed,distancedif/timetaken)
print(maxminspeed)