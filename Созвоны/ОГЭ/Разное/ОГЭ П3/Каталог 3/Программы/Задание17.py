f = open("dz_17_UQePshI.txt")
pari = []
a = []
for s in f:
    a.append(int(s))
for i in range(len(a)-1):
    if a[i] > 0 and a[i+1] > 0 and ((a[i]*a[i+1]) % 10) == ((a[i] + a[i+1]) % 10):
        pari.append(a[i] + a[i+1])
print(len(pari), max(pari))