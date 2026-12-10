import functools
import time


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Time taken: {elapsed:.6f} seconds")
        return result
    return wrapper


@timer
def print_even_numbers():
    evens = list(range(0, 100001, 2))
    for n in evens:
        print(n)
    return evens


if __name__ == "__main__":
    print_even_numbers()
