s = input()
j = len(s) - 1
l = list(s)
for i in range(len(l) // 2):
    l[i],l[j] = l[j],l[i]
    j -= 1
print("".join(l))