n = input()
d = {
    'M' : 1000,
    'CM' : 900,
    'D' : 500,
    'CD' : 400,
    'C' : 100,
    'XC' : 90,
    'L' : 50,
    'XL' : 40,
    'X' : 10,
    'IX' : 9,
    'V' : 5,
    'IV' : 4,
    'I' : 1
}
res = 0
for i in range(len(n)):
    if i < len(n) - 1 and d[n[i]] < d[n[i + 1]]:
        res -= d[n[i]]
    else:
        res += d[n[i]]
print(res)
