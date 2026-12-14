def reverse(n):
    t = str(n)
    return t[::-1]
s = input()
l1 = []
x = ""
res = ""
j = 0
for i in s:
    if i.isalpha():
        l1.append(i)
l1 = str(l1[::-1])
for i in s:
    if i.isalpha() and l1[j]:
        res += l1[j]
        j += 1
    else:
        x += i
    res += reverse(x)
print(res)