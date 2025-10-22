# tests/test_calculator.py

import pytest
from app.calculator import Calculator


class TestCalculator:
    """
    Набор тестов для класса Calculator.
    """

    def setup_method(self):
        """
        Этот метод будет вызываться перед каждым тестом.
        Создаем экземпляр калькулятора для использования в тестах.
        """
        self.calc = Calculator()

    def test_add_positive(self):
        """Позитивный тест для сложения"""
        assert self.calc.add(5, 3) == 8
        assert self.calc.add(-1, 1) == 0
        assert self.calc.add(0, 0) == 0

    def test_subtract_positive(self):
        """Позитивный тест для вычитания"""
        assert self.calc.subtract(10, 5) == 5
        assert self.calc.subtract(0, 5) == -5
        assert self.calc.subtract(-5, -5) == 0

    def test_multiply_positive(self):
        """Позитивный тест для умножения"""
        assert self.calc.multiply(4, 5) == 20
        assert self.calc.multiply(0, 100) == 0
        assert self.calc.multiply(-2, 3) == -6

    def test_divide_positive(self):
        """Позитивный тест для деления"""
        assert self.calc.divide(20, 4) == 5
        assert self.calc.divide(5, 2) == 2.5
        assert self.calc.divide(-9, 3) == -3
