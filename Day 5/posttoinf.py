s = input()
res = ""
t = []
for i in range(len(s)):
    if s[i].isalnum():
        t.append(s[i])
    elif s[i] in '+-*/^' and t:
        b = t.pop()
        a = t.pop()

        t.append('(' + a + s[i] + b + ')')
print("".join(t))