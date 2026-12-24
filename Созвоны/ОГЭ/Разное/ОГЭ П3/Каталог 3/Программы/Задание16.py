def F(n):
    if n <= 5:
        return 1
    if n % 2 == 0 and n > 5:
        return F(n//4 - 1)
    if n % 2 != 0 and n > 5:
        return n*n*n + 2
for n in range(1, 10000):
    if F(n) > 777:
        print(n)
        break