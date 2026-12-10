import functools
import time


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start_time
        print(f"Time taken: {elapsed:.6f} seconds")
        return result
    return wrapper


@timer
def print_even_numbers(start, end):
    if start % 2 != 0:
        start += 1
        
    evens = list(range(start, end + 1, 2))
    for n in evens:
        print(n)
    return evens


if __name__ == "__main__":
    print_even_numbers(1, 100000)
