for i in range(30000, 35000+1, 2):
    cnt = 0
    for j in range(1, int(i**0.5)+1):
        if j*j == i and i % 2 == 0:
            cnt += 1
            continue
        if i % j == 0:
            if j % 2 == 0:
                cnt += 1
            if i//j % 2 == 0:
                cnt += 1
        if cnt > 3:
            break
    if cnt == 3:
        print(i, i//2)
