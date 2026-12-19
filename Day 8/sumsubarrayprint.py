l = [5,2,2,1,0,5,2,3,5,5]
k = 10
left = 0
s = 0
for right in range(len(l)):
    s += l[right]
    while s > k:
        s -= l[left]
        left += 1
    if s <= k:
        right += 1
        if s == k:
            print(l[left:right])