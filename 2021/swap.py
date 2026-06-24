def sort(books):
	bt=0
	mt=0
	st=0
	for i in books:
		if i=="L":
			bt+=1
		elif i=="M":
			mt+=1
		else:
			st+=1
	return bt*"L"+mt*"M"+st*"S"
books=input()
def swap(books):
	queue=[books]
	num={books:0}
	sorted_books=sort(books)
	g=range(len(books))
	for i in queue:
		if i==sorted_books:
			return num[sorted_books]
		for a in g:
			for b in g:
				aa=i[a]
				bb=i[b]
				n=i[:a]+bb+i[a+1:]
				n=n[:b]+aa+i[b+1:]
				if n in queue:
					continue
				num[n]=num[i]+1
				queue.append(n)
print(swap(books))