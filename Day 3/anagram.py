s = input()
t = input()
freq = {}
if len(s) != len(t):
    print('Not Anagram')
for i in s:
    freq[i] = freq.get(i,0) + 1
for i,j in freq:
    if i in t:
        freq[i] -= 1
values = freq.values()
if (sum(values) == 0):
    print('Anagram')
else:
    print('Not Anagram')
