w1,h1,w2,h2 = map(int,input().split())
a1 = (w1+w2)*2+max(h1,h2)*2
a2 = (h1+h2)*2+max(w1,w2)*2
print(min(a1,a2))