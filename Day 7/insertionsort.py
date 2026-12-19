l = [9,4,1,5,6,2,3,8,7]

for i in range(1,len(l)):
    j = 0
    while j < i :
        if l[i] <= l[j]:
            l[i],l[j] = l[j],l[i]
        j += 1
print(l)
