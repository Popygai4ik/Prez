f = open("дз26:27:03.txt")
n, m = map(int, f.readline().split())
vse_pok = []
for s in f:
    vse_pok.append(int(s))
vse_pok.sort(reverse=True)
s1 = vse_pok[:m]
s2 = sum(s1)
vse_pok_skidka = list(set(s1))
for i in range(len(vse_pok_skidka)):
    if s2 - vse_pok_skidka[i] >= sum(s1)*0.75:
        s2 = s2 - vse_pok_skidka[i]
    else:
        break
print(sum(s1))
print(s2)