s = input()
n = int(input())

char = [s[0]]
last = 1
count = []
for i,ch in enumerate(s):
    if ch in "abcdefghijklmnopqrstuvwxyz" and i!=0:
        count.append(int(s[last:i]))
        char.append(ch)
        last = i+1
count.append(int(s[last:len(s)]))

# print(count)
# print(char)

totalen = sum(count)
n = n%totalen
for cn,ch in zip(count,char):
    n-=cn
    if n<0:
        print(ch)
        break