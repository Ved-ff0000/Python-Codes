l = [1,3,2,3,4,3,3,4,2,1,2]
f = {}
s = []
for i in l:
    f[i] = f.get(i,0) + 1
res = [-1] * len(l)
for i in range(len(l)):
    if s and f[l[i]] > f[l[s[-1]]]:
        idx = s.pop()
        res[idx] = l[i]
    s.append(i)
print(res)