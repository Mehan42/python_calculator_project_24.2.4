# app/calculator.py

class Calculator:
    """
    Простой класс калькулятор с базовыми арифметическими операциями.
    """

    def add(self, x, y):
        """Сложение"""
        return x + y

    def subtract(self, x, y):
        """Вычитание"""
        return x - y

    def multiply(self, x, y):
        """Умножение"""
        return x * y

    def divide(self, x, y):
        """Деление"""
        if y == 0:
            raise ValueError("Нельзя делить на ноль")
        return x / y
