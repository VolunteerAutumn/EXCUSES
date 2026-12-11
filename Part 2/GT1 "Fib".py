def fibonacci_in_range(low, high):
    if low <= 0 <= high:
        yield 0
        
    a, b = 1, 2
    while a <= high:
        if a >= low:
            yield a
        a, b = b, a + b

# I'm avoiding the duplicate 1. The task explicitly asked for the Fibonacci numbers within a certain range, not the Fibonacci sequence itself.

if __name__ == "__main__":
    print(list(fibonacci_in_range(-20, 10000)))
