stock = [10,4,5,90,120,80]
stack = []
res = [1]
for i in range(len(stock)):
    cnt = 0
    day = 1
    if stack and stack[-1] > stock[i]:
        day = 1
        res.append(day)
    elif stack and stack[-1] < stock[i]:
        for j in stack:
            if stock[i] > j:
                cnt += 1
        res.append(day + cnt)
    stack.append(stock[i])
print(res)