from abc import ABC, abstractmethod

class Strategy(ABC):
    @abstractmethod
    def execute(self, a, b):
        pass


class Addition(Strategy):
    def execute(self, a, b):
        return a + b


class Subtraction(Strategy):
    def execute(self, a, b):
        return a - b


class Multiplication(Strategy):
    def execute(self, a, b):
        return a * b


class Division(Strategy):
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Деление на ноль невозможно!")
        return a / b


class Calculator:
    def __init__(self):
        self._strategy = None

    def set_strategy(self, strategy: Strategy):
        self._strategy = strategy

    def calculate(self, a, b):
        if not self._strategy:
            raise ValueError("Стратегия не установлена!")
        return self._strategy.execute(a, b)


# Код для использования
if __name__ == "__main__":
    calc = Calculator()

    calc.set_strategy(Addition())
    print("Сложение:", calc.calculate(10, 5))  # 15

    calc.set_strategy(Subtraction())
    print("Вычитание:", calc.calculate(10, 5))  # 5

    calc.set_strategy(Multiplication())
    print("Умножение:", calc.calculate(10, 5))  # 50

    calc.set_strategy(Division())
    print("Деление:", calc.calculate(10, 5))  # 2.0
