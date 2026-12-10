import random

numbers = [random.randint(10, 10000) for _ in range(50)]


def outside_range(items, low, high):
    for i in items:
        if i < low or i > high:
            yield i


if __name__ == "__main__":
    for number in outside_range(numbers, 4500, 5000):
        print(number)
