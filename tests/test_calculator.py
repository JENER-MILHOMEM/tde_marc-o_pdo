import unittest
from src.calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_sum_positive_numbers(self):
        """Testa a soma de dois números positivos."""
        self.assertEqual(self.calc.sum(2, 3), 99) # Falha proposital para testar bloqueio do pipeline

    def test_sum_negative_numbers(self):
        """Testa a soma de dois números negativos."""
        self.assertEqual(self.calc.sum(-2, -3), -5)

    def test_sum_invalid_type(self):
        """Testa se a soma lança TypeError com argumentos inválidos."""
        with self.assertRaises(TypeError):
            self.calc.sum("2", 3)

    def test_subtract_numbers(self):
        """Testa a subtração de dois números."""
        self.assertEqual(self.calc.subtract(10, 4), 6)

    def test_subtract_invalid_type(self):
        """Testa se a subtração lança TypeError com argumentos inválidos."""
        with self.assertRaises(TypeError):
            self.calc.subtract(10, None)

    def test_multiply_numbers(self):
        """Testa a multiplicação de dois números."""
        self.assertEqual(self.calc.multiply(3, 4), 12)

    def test_multiply_by_zero(self):
        """Testa a multiplicação por zero."""
        self.assertEqual(self.calc.multiply(5, 0), 0)

    def test_multiply_invalid_type(self):
        """Testa se a multiplicação lança TypeError com argumentos inválidos."""
        with self.assertRaises(TypeError):
            self.calc.multiply([3], 4)

    def test_divide_numbers(self):
        """Testa a divisão de dois números."""
        self.assertEqual(self.calc.divide(10, 2), 5.0)

    def test_divide_by_zero(self):
        """Testa se a divisão por zero lança ValueError."""
        with self.assertRaises(ValueError):
            self.calc.divide(5, 0)

    def test_divide_invalid_type(self):
        """Testa se a divisão lança TypeError com argumentos inválidos."""
        with self.assertRaises(TypeError):
            self.calc.divide(10, "2")

if __name__ == '__main__':
    unittest.main()
