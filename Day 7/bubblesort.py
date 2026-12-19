l = [9,4,1,5,6,2,3,8,7]
for j in range(len(l)):
    for i in range(0, len(l)-j-1):
        if l[i] > l[i+1]:
            l[i], l[i+1] = l[i+1], l[i]

print(l)