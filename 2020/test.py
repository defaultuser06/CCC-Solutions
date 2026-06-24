from subprocess import call
from time import time
start_1=time()
call(['powershell',"""$pipe="3`n4`n3 10 8 14`n1 11 12 12`n6 2 3 9`n" ; $pipe|py escape.py"""])
print(f"\x1b[36m{time()-start_1}\x1b[31m (Breadth-first)\x1b[0m")
start_2=time()
call(['powershell',"""$pipe="3`n4`n3 10 8 14`n1 11 12 12`n6 2 3 9`n" ; $pipe|py 'escape 4.py'"""])
print(f"\x1b[36m{time()-start_2}\x1b[31m (Depth-first)\x1b[0m")