s = input()
res = ""
t = []
for i in range(len(s)-1,-1,-1):
    if s[i].isalnum():
        t.append(s[i])
    elif s[i] in '+-*/^' and t:
        a = t.pop()
        b = t.pop()

        t.append(a + b + s[i])
print("".join(t))