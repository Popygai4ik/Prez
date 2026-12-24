from string import printable

alf = printable[:35]
for x in alf:
    for y in alf:
        n1 = (3*35**5+2*35**4+int(y, 35)*35**3 +
              int(x, 35)*35**2+ 1 * 35**1 + 3*35**0)
        n2 = (6*35**4 + int(y, 35)*35**3 + int(x, 35)*35**2 +
              2*35**1 + 5*35**0)
        if (n1 + n2) % 47 == 0:
            break
    else:
        y = "7"
        n1 = (3 * 35 ** 5 + 2 * 35 ** 4 + int(y, 35) * 35 ** 3 +
              int(x, 35) * 35 ** 2 + 1 * 35 ** 1 + 3 * 35 ** 0)
        n2 = (6 * 35 ** 4 + int(y, 35) * 35 ** 3 + int(x, 35) * 35 ** 2 +
              2 * 35 ** 1 + 5 * 35 ** 0)
        print((n1 + n2) // 5)

