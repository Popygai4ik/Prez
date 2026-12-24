from string import printable
# print(int(printable[:24], 24))
def to24(n):
    s = ""
    alf = printable[:24].upper()
    while n > 0:
        s += alf[n % 24]
        n //= 24
    return s[::-1]

n = (2 * 6144**2030 + 1536**2029 -
     2 * 384 * 2028 + 96**2027
     - 2*24*2026 - 2304)

p24 = to24(n)
cn = 0
for c in p24:
    if int(c, 24) > 7:
        cn+=1
print(cn)
