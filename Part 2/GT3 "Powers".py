def square(x):
    return x * x

def cube(x):
    return x * x * x

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def calculate(list_to_work, function_to_call):
    for i in list_to_work:
        yield function_to_call(i)

if __name__ == "__main__":
    print("Squares:")
    print(list(calculate(numbers, square))) 

    print("\nCubes:")
    print(list(calculate(numbers, cube)))
