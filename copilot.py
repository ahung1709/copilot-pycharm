# function that returns prime numbers in a given range
def prime_numbers_in_range(start, end):
    primes = []
    for num in range(start, end + 1):
        if num > 1:  # prime numbers are greater than 1
            for i in range(2, int(num**0.5) + 1):
                if (num % i) == 0:
                    break
            else:
                primes.append(num)
    return primes

primes = prime_numbers_in_range(1, 100)
print(primes)

# function that returns fibonacci sequence up to n terms
def fibonacci_sequence(n):
    fib_sequence = []
    a, b = 0, 1
    for _ in range(n):
        fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence