def fib_up_to_value(limit):
    """Генератор: выдаёт числа Фибоначчи, пока значение <= limit."""
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b

def main():
    try:
        limit = int(input("Введите предел по значению (целое n >= 0): "))
        if limit < 0:
            print("Ошибка: введите неотрицательное целое число.")
            return
    except ValueError:
        print("Ошибка: введено не целое число.")
        return

    print(f"Числа Фибоначчи <= {limit}:")
    for val in fib_up_to_value(limit):
        print(val)

if __name__ == "__main__":
    main()
