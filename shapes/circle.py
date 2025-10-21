from typing import Optional
import math
from shapes.primitives import Point
from shapes.shape import Shape


class Circle(Shape):
    def __init__(self, radius: float, center: Optional[Point]=None):
        if radius <=0:
            raise ValueError('radius cant be 0 or negative')
        self.radius = radius
        self.center = center

    def area(self) -> float:
        return math.pi * (self.radius**2)

    def __contains__(self, point: Point):
        if not self.center:
            super().contains(self, point)
        sqr_dist = (self.center.x-point.x)**2 + (self.center.x-point.x)**2
        return self.center.getDist(point) <= self.radius**2
