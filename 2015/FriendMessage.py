friendmessages=dict()
stdout=[]
def sendMessage(friendNum):
    for i in friendmessages:friendmessages[i]+=1
    friendmessages[friendNum]=0
def replyMessage(friendNum):
    for i in friendmessages:friendmessages[i]+=1
    try:
        friendmessages[friendNum]
    except KeyError:
        friendmessages[friendNum]=0
    stdout.append(friendmessages[friendNum])
    del friendmessages[friendNum]
def wait(time):
    for i in friendmessages:friendmessages[i]+=time
def processCommand(command):
    cmd=command.split(" ")[0]
    arg=command.split(" ")[1]
    arg=int(arg)
    if cmd=="W" or cmd=="w":
        wait(arg)
    if cmd=="S" or cmd=="s":
        sendMessage(arg)
    if cmd=="R" or cmd=="r":
        replyMessage(arg)
for i in range(int(input())):
    processCommand(input())
for i in friendmessages:
    stdout.append(-1)
for s in stdout:
    print(s)
