def seeIfConsistent(parnterGroup1,partnerGroup2):
    store_dict={p1:p2 for p1,p2 in zip(parnterGroup1,partnerGroup2)}
    for p1,p2 in store_dict.items():
        if p1!=p2 and store_dict[p2]==p1:
            continue
        else:
            return False
    return True
input("") # Useless variable - discard it
p1s=input("").split(" ")
p2s=input("").split(" ")
if seeIfConsistent(p1s,p2s):
    print("good")
else:
    print("bad")
