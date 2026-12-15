d = {
    '-':1,
    '+': 1,
    '*': 2,
    '/': 2,
    '^' : 3,
    '(' : 0,
    ')' : 0
    }
s = input()
r = ""
t = []
s = s[::-1]
s = ''.join(')' if ch == '(' else '(' if ch == ')' else ch for ch in s)
for i in range(len(s)):
    if s[i].isalnum():
        r += s[i]
    elif s[i] == '(':
        t.append(s[i])
    elif s[i] == ')':
        while t and t[-1] != '(':
            r += t.pop()
        if t:
            t.pop()
    elif s[i] in '+-*/^':
        while t and t[-1]  != '(' and (d[t[-1]] > d[s[i]] or d[t[-1]] == d[s[i]] and s[i] != '^'):
            r += t.pop()
        t.append(s[i])
while t :
    x = t.pop()
    if x != '(':
        r += x
print(r[::-1])