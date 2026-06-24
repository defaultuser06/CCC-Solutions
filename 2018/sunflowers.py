def rotate_array(array):
    return [list(d)[::-1] for d in zip(*array)]
sunflour_arrays=[]
for i in range(int(input())):
    sunflour_arrays.append(input().split(" "))
def check_array(array):
    """
    Checks if an array meets the requirements.
    """
    def _check(array):
        for line_ in array:
            last=0 
            for line in line_:
                if int(line)<int(last):
                    return False
                last=line
        return True
    return _check(array) and _check(zip(*array))
for i in range(4):
    # print(sunflour_arrays)
    if check_array(sunflour_arrays):
        for l in sunflour_arrays:
            for ll in l:
                print(ll,end=" ")
            print()
        exit(0)
    sunflour_arrays=rotate_array(sunflour_arrays)
    # for l in sunflour_arrays:
        # for ll in l:
            # print(ll,end=" ")
    # print("\n-----")
print("Not possible") 