l = [2,1,5,1,3,2]
k = 3
s = sum(l[:k])
m = s
for i in range(k,len(l)):
    s += l[i]
    s -= l[i - k]
    m = max(m,s)
print(m)