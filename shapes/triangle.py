from itertools import product
import math
from shapes.primitives import Point, Segment
from shapes.shape import Shape


EPSILON_COS = 1e-7


class Triangle(Shape):
    def __init__(self, a, b, c):
        if all((type(elm) in (float, int)) for elm in (a,b,c)):
            self._createFromSides((a,b,c))
        elif all(type(elm) == Point for elm in struct):
            self._createFromPoints((a,b,c))
        else:
            raise TypeError('unsupported struct type')

    def _createFromSides(self, sides):
        if not all(side>0 for side in sides):
            raise ValueError("triangle can't have negative side length")
        s1, s2, s3 = sorted(sides)
        if s3 >= s1 + s2:
            raise ValueError('impossible triangle configuration')
        self._sides = (s1, s2, s3)

    def _createFromPoints(self, points: tuple[Point, Point, Point]):
        sides = (Segment(p1, p2) for p1, p2 in product(points) if p1 != p2)

        sides = tuple(sorted(sides, key=lambda seg: seg.getLen()))
        if not all(side.getLen()!=0. for side in sides):
            raise ValueError('triangle is detenerated')
        self._points = points

    @property
    def sides(self):
        if self._sides:
            return self._sides
        return (p1.getDict(p2) for p1, p2 in product(points) if p1 != p2)

    def area(self) -> float:
        # by Gerons formulae
        s1, s2, s3 = self.sides
        half_meter = sum((s1, s2, s3))/2
        geronsArea = (half_meter*(half_meter-s1)*(half_meter-s2)*(half_meter-s3))**0.5
        return geronsArea
    
    def is_right_triangle(self) -> bool:
        # by cos theorem, cos of angle against max side must be 0
        s1, s2, s3 = self.sides
        cosAgainstMax = -(s3**2 - s1**2 - s2**2)/(2 * s1 * s2)

        # for float
        return math.fabs(cosAgainstMax)<EPSILON_COS
    
    def __contains__(self, point: Point):
        if self._sides:
            super().contains(self, point)
        raise NotImplementedError()
            
