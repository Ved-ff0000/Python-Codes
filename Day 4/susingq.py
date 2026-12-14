q1 = []
q2 = []
def push(n):
    for i in range(len(q1)):
        l = q1.pop(0)
        q2.append(l)
    q1.append(n)
    for i in range(len(q2)):
        q1.append(q2.pop(0))
push(2)
push(2)
push(3)
push(4)
push(5)
push(298)
print(q1)