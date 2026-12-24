from string import printable


def per(n, m):
    s = ''
    alf = printable[:m]
    while n > 0:
        s += alf[n % m]
        n = n // m
    return s[::-1]

for x in range(3, 36):
    if int('22', x) + int("60",7) == int("130", x + 1):
        print(per(x, 5))