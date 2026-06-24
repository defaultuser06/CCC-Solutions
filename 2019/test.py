import w_queue
import w_stack
import time
start_1=time.time()
w_queue.find("ab",6,"aaaba",{
    "aa":"ab",
    "ab":"bb",
    "b":"aa"
})
print(time.time()-start_1)


start_2=time.time()
w_stack.find("ab",6,"aaaba",{
    "aa":"ab",
    "ab":"bb",
    "b":"aa"
})
print(time.time()-start_1)