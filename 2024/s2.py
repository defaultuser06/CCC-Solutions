from collections import defaultdict


t,n = map(int,input().split())
for _ in range(t):
    s = input()
    counts = defaultdict(int)
    for c in s:
        counts[c]+=1
    
    state = counts[s[0]]>1
    try:
        for c in s:
            # print(f"{c}:{counts[c]>1} == {state}")
            if state!=(counts[c]>1):
                raise OSError
            state=not state
        print("T")
    except OSError:
        print("F")