l = [1,1,1,0,2,1,1,4,1,1,1,1,2]
k = 5
s = 0
m = 0
left = 0
for right in range(len(l)):
    s += l[right]
    while s >= k:
        m = max(m,right - left )
        s -= l[left]
        left += 1
print(m)