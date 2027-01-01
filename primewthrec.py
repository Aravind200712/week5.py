def prime(n, i):
    if n <= 1:
        return False
    if i == n:
        return True
    if n % i == 0:
        return False
    return prime(n, i + 1)

n = int(input("Enter a number: "))

if prime(n, 2):
    print("Prime Number")
else:
    print("Not a Prime Number")
