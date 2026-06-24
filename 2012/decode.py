letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
letters2=letters[1:]+letters[0]
dic=dict()
for i in range(len(letters)):
    dic[letters2[i]]=letters[i]
def shift(letter,times=1):
    """Shifts a letter backwards by a given number of times with a default of 1.
    """
    letter=letter.upper()
    if times==1:
        return dic[letter]
    else:
        return shift(dic[letter],times-1)
k=int(input())
m=input("")
d=str()
for i in range(len(m)):
    e=m[i]
    d+=shift(e,3*(i+1) + k)
print(d)
