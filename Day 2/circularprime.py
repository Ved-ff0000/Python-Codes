def rotatenumber(n):
    ld = n % 10
    temp = n
    lenght = len(str(abs(n)))
    return ld * (10 ** (lenght - 1)) + temp // 10

def isPrime(n):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def circularPrime(n):
    temp = n
    while True:
        if not isPrime(temp):
            return False
        temp = rotatenumber(temp)

        if temp == n:
            break
    return True
n = int(input())
if circularPrime(n):
    print('Is Circular Prime')
else:
    print('Is NOT Circular Prime')   