l = [2,3,1,2,4,3]
t = 7
left = 0
s = 0
ans = float('inf')
for right in range(len(l)):
    s += l[right]
    while s >= t:
        ans = min(ans, right - left + 1)
        s -= l[left]
        left += 1
if ans == float('inf'):
    print(0)
print(ans)