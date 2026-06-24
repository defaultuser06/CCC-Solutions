def find(start,number,end,rule):
	stack = [start]
	visited=[start]
	count={start:0}
	parent={start:None}
	rules={start:None}
	pos={start:0}
	while stack:
		i=stack.pop()
		before=i
		if count[i]==number and i==end:
			current=i
			print_stack=[]
			while pos[current] and parent[current]: # all have to be something
				pos_=pos[current]
				rule_=rules[current]
				parent_=parent[current]
				print_stack.insert(0,f"{rule_+1} {pos_+1} {current}")
				current=parent[current]
			for p in print_stack:
				print(p)
			return
		if count[i]>number:
			continue
		for k,v in rule.items():
			for index in range(len(before)+1-len(k)):
				item=before[index:len(k)+index]
				if item==k:
					replaced=before[:index]+v+before[index+len(k):]
					if replaced not in visited:
						stack.append(replaced) 
						visited.append(replaced)   
						parent[replaced]=before
						count[replaced]=count[before]+1
						pos[replaced]=index
						rules[replaced]=list(rule.keys()).index(k)
					# print(stack,count)

d={
	"aa":"ab",
	"ab":"bb",
	"b":"aa"
}
find("ab",4,"aaab",d)