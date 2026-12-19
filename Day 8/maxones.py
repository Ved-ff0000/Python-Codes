l = [1,1,0,0,1,0,1,1,1,0,0,1,1,1,0,0,1]
k = 2
zero = 0
m = 0
j = 0
i = 0
while j < len(l):
    if l[j] == 0:
        zero += 1
    while zero > k:
        if l[i] == 0:
            zero -= 1
        i += 1
    m = max(m, j - i + 1)
    j += 1
print(m)