def to9(n):
    s = ''
    while n > 0:
        s += str(n % 9)
        n //= 9
    return s[::-1]
# print(int(to9(123442534), 9))

for x in range(1, 6030 + 1):
    d = 9 ** 260 + 9**160 + 9 ** 60 - x
    nine = to9(d)
    if nine.count("5") > nine.count("6") \
        and nine.count("6") > 0:
        print(x)