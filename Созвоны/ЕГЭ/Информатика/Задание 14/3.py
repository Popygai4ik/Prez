n = 27**18 + 43 ** 12 - 5 ** 9
p8 = oct(n)[2:]
cn7 = p8.count('7')
p16 = hex(cn7)[2:]
print(p16)

s = '1111'
sum = sum(int(i) for i in p16)
print(sum)