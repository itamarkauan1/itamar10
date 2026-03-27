from django.test import TestCase

from .calculator import Calculator


class CalculatorTestCase(TestCase):
    def test_add(self):
        calc = Calculator()
        self.assertEqual(calc.add(2, 3), 5)

    def test_subtract(self):
        calc = Calculator()
        self.assertEqual(calc.subtract(5, 3), 2)
        self.assertEqual(calc.subtract(3, 5), -2)

    def test_multiply(self):
        calc = Calculator()
        self.assertEqual(calc.multiply(2, 3), 6)
        self.assertEqual(calc.multiply(0, 5), 0)

    def test_divide(self):
        calc = Calculator()
        self.assertEqual(calc.divide(6, 2), 3)
        self.assertEqual(calc.divide(5, 2), 2.5)
        with self.assertRaises(ZeroDivisionError):
            calc.divide(5, 0)
