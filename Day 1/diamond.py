n = 4
p = n
q = n
for i in range(9):
    for j in range(9):
        if j >= p and j <= q:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    if i < n:
            p -= 1
            q += 1
    else:
            p += 1
            q -= 1
    print()