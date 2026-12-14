l = [1,0,0,2,0,3,0,4]
j = 0
for i in range(len(l)):
    if l[i] != 0:
        l[j] = l[i]
        j += 1
while j < len(l):
    l[j] = 0
    j += 1

print(l)