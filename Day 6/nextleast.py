l = [4,5,2,10,8]
s = []
res = [-1]*len(l)
for i in range(len(l)-1, -1, -1):

    while s and l[s[-1]] >= l[i]:
        s.pop()

    if s:
        res[i] = l[s[-1]]

    s.append(i)

print(res)