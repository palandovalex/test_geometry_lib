import unittest
import math
from shapes.triangle import Triangle


class TestTriangle(unittest.TestCase):
    def test_area(self):
        test_cases = {
            (3.0, 4.0, 5.0): 6.0,
            (1.0, 1.0, 1.41421356237): 0.5,
            }

        
        for struct, area in test_cases.items():
            triangle = Triangle(*struct)
            self.assertAlmostEqual(triangle.area(), area)

    def test_right_triangle(self):
        triangle = Triangle(3, 4, 5)
        self.assertTrue(triangle.is_right_triangle())

    def test_not_right_triangle(self):
        triangle = Triangle(2, 4, 5)
        self.assertFalse(triangle.is_right_triangle())

    def test_non_existing_triangle(self):
        with self.assertRaises(ValueError):
            Triangle(1, 1, 3)

    def test_negative_side(self):
        with self.assertRaises(ValueError):
            Triangle(-1, 2, 2)

if __name__ == '__main__':
    unittest.main()
