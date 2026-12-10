def vertical_line(symbol):
    for _ in range(10):
        print(symbol)

def horizontal_line(symbol):
    print(symbol * 10)

def show_line(symbol, function_to_call):
    function_to_call(symbol)


if __name__ == "__main__":
    show_line("$", vertical_line)
    show_line("*", horizontal_line)
