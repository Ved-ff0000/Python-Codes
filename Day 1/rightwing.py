n = 4
p = 5
for i in range(1,8):
    for j in range(1,6):
        if j < p:
            print(' ',end=' ')
        else:
            print('*',end=' ')
    if i < n :
        p -= 1
    else:
        p += 1
    print()