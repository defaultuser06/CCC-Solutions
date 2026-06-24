cyclewords=input()
cycle=input()
def is_cycle(word,word2):
    def move(word):
        word=word[1:]+word[0]
        return word
    for i in word:
        word=move(word)
        if word==word2:
            return True
    return False
for i in range(len(cyclewords)+1):
    for ii in range(len(cyclewords[i:])+i+1):
        text=cyclewords[i:ii]
        if is_cycle(text,cycle):
            print("yes")
            exit(0)
print('no')