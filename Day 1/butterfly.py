n = 4
p = 1

for i in range(1,10):
    for j in range(1,6):
        if j <= p:
            print('*',end = ' ')
        else:
            print(' ',end=' ')
    for j in range(5,0,-1):
        if j <= p:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    if i <= n:
        p += 1
    else:
        p -= 1
    print()