a = input()
b = input()

for silentkey in "abcdefghijklmnopqrstuvwxyz-":
    if (silentkey not in a) and silentkey!="-":
        continue
    new = "".join(filter(lambda x:x!=silentkey,list(a)))
    
    if len(new)!=len(b):
        continue

    # compare NEW and B
    answers = set()
    for c1,c2 in zip(new,b):
        if c1!=c2 and c1!=silentkey: # replace c1 with c2?
            answers.add((c1,c2))

    if len(answers)==1:
        print(*list(answers)[0])
        print(silentkey)
