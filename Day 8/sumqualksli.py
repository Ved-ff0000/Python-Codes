l = [5,2,2,1,6,4,2,3,5,5]
m = []
k = 10
left = 0
count = 0
for right in range(len(l)-1,-1,-1):
    m.append(l[left])
    m.append(l[right])
    if sum(m) == k:
        count += 1
        continue
    elif sum(m) < k:
        right += 1
    elif sum(m) > k:
        left += 1
print(count)