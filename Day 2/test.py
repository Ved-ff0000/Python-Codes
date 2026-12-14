def nthprimenumber(n):
    primes = [2,3,5,7]
    cnt = 0
    t = 8
    while True :
        f = 0
        for i in range(2, int(t ** 0.5) + 1):
            if n % i == 0:
                f = 1
                break
        if n < len(primes):
            return primes[n - 1]
        elif f == 0:
            c += 1
            if c == n:
                return t
        t += 1

inp = int(input())
temp = inp
l1 = [], l2 = []
while inp:
    digit = inp % 10
    l1.append(digit)
    inp = inp // 10
for i in l1:
    l2.append(nthprimenumber(i))
print(sum(l2))
