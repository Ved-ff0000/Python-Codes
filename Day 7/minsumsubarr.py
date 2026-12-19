l = [5,2,2,1,0,5,2,3,5,5]
t = 10
left = 0
s = 0
ans = float('inf')
for right in range(len(l)):
    s += l[right]
    while s == t or s > t:
        ans = min(ans, right - left + 1)
        s -= l[left]
        left += 1
if ans == float('inf'):
    print(0)
print(ans)