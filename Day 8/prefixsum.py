l = [2,1,6,-1,2,-3,-4,-1]
j = 1
pre = [0]
for i in range(len(l)):
    pre.append(l[i] + pre[j-1])
    j += 1
pre.pop(0)
print(pre)