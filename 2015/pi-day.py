def pi(k,m,min=1):
    """Calculates the possibilities.
    :param k The number of pies
    :param m The number of mathmaticians.
    """
    if k==m or k==1:
        return [k]
    for i in range(min,k//m+1):
        yield [i]+pi(k,m,k-i)
print(*pi(int(input()),int(input())))