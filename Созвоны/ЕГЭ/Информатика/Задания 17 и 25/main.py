'''
номер 4
for i in range(300_123, 300_140 + 1):
    if int(i ** 0.5) != i**0.5:
        deli = []
        for j in range(1, int(i ** 0.5) + 1):
            if i % j == 0:
                deli.append(j)
                deli.append(i // j)
                
            if len(deli) > 4:
                break
    deli = list(set(deli))
    if len(deli) == 4:
        print(i, sum(deli)/4)
'''
'''
cnt = 0
for i in range(600_001,601_000):
    deli = []
    for j in range(2, int(i ** 0.5) + 1):
        if j * j == i:
            deli.append(j)
        elif i % j == 0:
            deli.append(j)
            deli.append(i//j)

    if len(deli)>=2:
        deli.sort()
        f = deli[0] * deli[-2]
        if f!=0 and f % (deli[0]+ deli[1]) == 0:
            print(i,f)
            cnt += 1
    if cnt == 5:
        break
    
'''
