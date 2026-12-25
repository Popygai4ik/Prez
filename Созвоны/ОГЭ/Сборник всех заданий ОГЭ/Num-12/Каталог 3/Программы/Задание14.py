x = 17**63 + 2**55 - 98
cnt = 0
while x > 0:
    if x % 7 == 2:
        cnt += 1
    x = x//7
print(cnt)