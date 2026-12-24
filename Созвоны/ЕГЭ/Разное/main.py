

def Del(n, m):
    return n % m == 0

for A in range(1, 10000):
    A_podoshel = True

    for x in range(1, 10000):
        if  (Del(x,15) <= ((not Del(x,A)) <= (not Del(x,3)))) == False:
            A_podoshel = False
            break

    if A_podoshel:
        print(A)