n = int(input())
scores = [int(input()) for _ in range(n)]

first= max(scores)
scores = list(filter(lambda x:x!=first,scores))
second = max(scores)
scores = list(filter(lambda x:x!=second,scores))
third = max(scores)
print(third,scores.count(third))