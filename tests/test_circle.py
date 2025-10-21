import unittest
import math
from shapes.circle import Circle


class TestCircle(unittest.TestCase):
    def test_area(self):
        areas_tests = {
            2: (4*math.pi),
            9: (81*math.pi),
            1.41421356237: (2.*math.pi),
            }

        for radius, area in areas_tests.items():
            circle = Circle(radius)
            self.assertAlmostEqual(circle.area(), area)

    def test_negative_radius(self):
        with self.assertRaises(ValueError):
            Circle(-1)


if __name__ == '__main__':
    unittest.main()
