# devok = ["Даша", "Маша","Мила"]
#
# for name in devok:
#     print(f"Привет, {name}!")
from string import printable

alf = printable[:9]
for x in alf:
    n1 = int(f"2{x}{x}86", 9)
    n2 = int("72" + x + "38", 9)
    if (n1 + n2) % 14 == 0:
        print((n1 + n2) // 14)