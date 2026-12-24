s = 4 ** 210 + 2 ** 209 - 2 ** 107 - 2
bini = bin(s)[2:]
print(bini.count('1'))