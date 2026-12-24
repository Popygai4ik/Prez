for x in range(16, 37):
    n1 = int("AC267D", x)
    n2 = int("A04A9F", x)
    if (n1 + n2) % x == 0:
        print(x)