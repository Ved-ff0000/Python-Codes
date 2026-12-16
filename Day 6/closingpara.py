s = '[ABC[23]][89]'
stack = []
pos = 0
for i in range(pos,len(s)):
    
    stack.append(i)
    if stack and s[i] == ']':
        while stack and s[stack[-1]] != '[':
            stack.pop()
        if stack:
            stack.pop()
    if not stack:
        print(i)
        break
         