n = int(input("Enter n: "))

# Sum of natural numbers
s = 0
for i in range(1, n + 1):
    s += i
print("Sum =", s)

# Factorial
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Factorial =", fact)

# Prime check
if n <= 1:
    print("Not Prime")
else:
    is_prime = True
    i = 2
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break
        i += 1

    if is_prime:
        print("Prime")
    else:
        print("Not Prime")
