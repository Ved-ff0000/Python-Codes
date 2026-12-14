
top = -1
n = int(input())
commands = []
values = []
stack = []

for _ in range(n):
    parts = list(map(int, input().split()))
    commands.append(parts[0])
    if len(parts) > 1:
        values.append(parts[1])
def push(n):
    global top
    top += 1
    stack.append(n)
def pop():
    global top
    if top == -1:
        return 'Stack Underflow'
    l = stack[top]
    top -= 1
    return l 
def display():
    if top == -1 :
        return 'Stack is empty'
    return stack
def seek():
    if top == -1:
        return 'Stack is empty'
    return stack[top]
def t():
    return top
j = 0
for cmd in commands:
    if cmd == 1:
        push(values[j])
        j += 1
    elif cmd == 2:
        print(pop())
    elif cmd == 3:
        print(display())
    elif cmd == 4:
        print(seek())
    elif cmd == 5:
        print(t())