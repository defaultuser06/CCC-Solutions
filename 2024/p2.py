d = int(input())
sizes = []
while True:
    try:
        sizes.append(int(input()))
    except EOFError:
        break
    except ValueError:
        break

for s in sizes:
    if d>s:
        d+=s
    else:
        print(d)
        break