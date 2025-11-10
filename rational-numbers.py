def rational_numbers():
    yield 0
    
    n = 1
    while True:
        for num in range(1, n):
            den = n - num
            if den > 0:
                g = gcd(num, den)
                num //= g
                den //= g
                
                yield f"{num}/{den}"
                yield f"-{num}/{den}"
        
        n += 1

def gcd(a, b): # GCD (НОД) - наибольший общий делитель
    while b:
        a, b = b, a % b
    return a


# Пример
gen = rational_numbers()

print("Первые 20 рациональных чисел:")
for i, num in enumerate(gen):
    if i >= 20:
        break
    print(num, end=", ")