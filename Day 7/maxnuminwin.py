l = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
m = l[:k]
max_num = [max(m)]
for i in range(k,len(l)):
    m.pop(0)
    m.append(l[i])
    max_num.append(max(m))
print(max_num)