import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from calculator import add, divide, multiply, subtract  # noqa: E402


class TestCalculator(unittest.TestCase):
    def test_add_returns_sum(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-2, 3), 1)
        self.assertEqual(add(2.5, 3.5), 6.0)

    def test_subtract_returns_difference(self):
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(-2, -3), 1)
        self.assertEqual(subtract(2.5, 1.0), 1.5)

    def test_multiply_returns_product(self):
        self.assertEqual(multiply(4, 5), 20)
        self.assertEqual(multiply(-4, 5), -20)
        self.assertEqual(multiply(2.5, 2), 5.0)

    def test_divide_returns_quotient(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(-9, 3), -3)
        self.assertEqual(divide(5, 2), 2.5)

    def test_divide_by_zero_raises_error(self):
        with self.assertRaisesRegex(ZeroDivisionError, "Cannot divide by zero."):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
