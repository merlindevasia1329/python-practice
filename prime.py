def is_prime(n):
    if n < 2:
        return False

    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False

    return True


def primes_in_range(a, b):
    return [number for number in range(a, b + 1) if is_prime(number)]

print(primes_in_range(10, 30))
print(primes_in_range(24, 28))