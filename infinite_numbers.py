def cyclic_generator(seq):
    """Бесконечный генератор, циклически возвращающий элементы seq."""
    if not seq:
        return
    i = 0
    length = len(seq)
    while True:
        yield seq[i % length]
        i += 1

def main():
    try:
        count = int(input("Введите количество чисел для вывода (целое >= 0): "))
        if count < 0:
            print("Ошибка: введите неотрицательное целое число.")
            return
    except ValueError:
        print("Ошибка: введено не целое число.")
        return


    base_seq = [1, 2, 3]

    gen = cyclic_generator(base_seq)
    print(f"Первые {count} чисел циклической последовательности {base_seq}:")
    for _ in range(count):
        print(next(gen))

if __name__ == "__main__":
    main()
