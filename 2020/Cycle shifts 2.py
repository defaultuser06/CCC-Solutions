def get_all_possibilities(word):
    def move(word):
        word=word[1:]+word[0]
        return word
    for i in word:
        word=move(word)
        yield word
cycle=input("")
find=input("")
for pos in get_all_possibilities(find):
    if pos in cycle:
        print("yes")
        exit(0)
print("no")