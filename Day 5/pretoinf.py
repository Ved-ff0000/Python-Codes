s = input()
t = []
res = ""
for i in range(len(s)-1,-1,-1):
    if s[i].isalnum():
        t.append(s[i])
    else:
        a = t.pop()
        b = t.pop()
        t.append('(' + a + s[i] + b + ')')
print("".join(t))