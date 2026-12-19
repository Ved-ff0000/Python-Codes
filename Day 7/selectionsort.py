l = [9,4,1,5,6,2,3,8,7]
for i in range(len(l)):
    j = i + 1
    while j < len(l):
        if l[j] < l[i]:
            l[j],l[i] = l[i],l[j]
        j+=1
print(l)
