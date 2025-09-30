import unittest
from src.calculator import add, subtract, divide 
class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(-1, -1), -2)
    
    def test_subtract(self):
        self.assertEqual(subtract(4,2), 2)
        self.assertEqual(subtract(6,2), 4)
        self.assertEqual(subtract(1, 3), -2)

    def test_divide(self):
        self.assertEqual(divide(6, 2), 3)
        self.assertEqual(divide(9, 3), 3)
        self.assertEqual(divide(50, 10), 5)

    if __name__ == '__main__':
        unittest.main()