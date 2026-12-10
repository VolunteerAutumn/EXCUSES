def odd_numbers(start, end):
    for i in range(start, end + 1):
        if i % 2 != 0:
            yield i


if __name__ == "__main__":
    for num in odd_numbers(1, 10):
        print(num)
