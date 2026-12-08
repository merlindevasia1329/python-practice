def power(base, exp):
    if exp == 0:            # Base case
        return 1
    return base * power(base, exp - 1)  # Recursive case

print(power(2, 5))
print(power(5, 0))
print(power(3, 4))