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
    sortedbooks=sort(books)
    times=0
    for index in range(len(books)):
        if books[index]!=sortedbooks[index]:
            times+=1
    if times//2==times/2:
        return int(times/2)
    return times//2+1
print(swap(books))