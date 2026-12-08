calls = 0

def fib(n):
    global calls
    calls += 1

    if n == 0:              
        return 0
    if n == 1:              
        return 1
    return fib(n - 1) + fib(n - 2)  

print([fib(n) for n in range(8)])

calls = 0
print("fib(4) =", fib(4), "using", calls, "calls")