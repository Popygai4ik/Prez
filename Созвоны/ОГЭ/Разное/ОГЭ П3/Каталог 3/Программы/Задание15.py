def F(n):
    try:
        if n < 2:
            return n
        elif n >= 2 and n % 2 == 0:
            return F(n / 2) + 1
        elif n >= 2 and n % 2 !=0:
            return F(3 * n + 1) + 1
    except RecursionError:
        return -10**8
count = 0
for n in range (1, 10001):
    if F(n) > 150 and count < 2:
        count += 1
        print(n)
    if count == 2:
        break
