def find(start,number,end,substutions):
	stack = [start]
	# visited=[start] #! UNUSED
	count={start:0}
	parent={start:None}
	used_rules={start:None}
	pos={start:0}
	while stack:
		i=stack.pop()
		before=i
		if count[i]==number and i==end:
			cur=i
			print_stack=[]
			while parent[cur]:
				print_stack.insert(0,f"{pos[cur]+1} {used_rules[cur]+1} {cur}")
				cur=parent[cur]
			for p in print_stack:
				print(p)
			return
		if count[i]>number:
			continue
		for k,v in substutions.items():
			for ix in range(len(before)+1-len(k)):
				selected=before[ix:len(k)+ix]
				if selected==k:
					rplc=before[:ix]+v+before[ix+len(k):]
					stack.append(rplc) 
					# visited.append(rplc)   #! program does not need visited 
					parent[rplc]=before
					count[rplc]=count[before]+1
					pos[rplc]=ix
					used_rules[rplc]=list(substutions.keys()).index(k)
if __name__ == "__main__":
	sub=list()
	for _ in range(3):
		sub.append(input(f"Rule {_+1}: ").split(" "))
	l=input("Last line: ").split(" ")

	find(l[1],int(l[0]),l[2],dict(sub))