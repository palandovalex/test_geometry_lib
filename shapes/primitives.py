from abc import ABC, abstractmethod


class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def getDist(self, p2: 'Point') -> float:
        return ((self.x - p2.x)**2 + (self.y - p2.y)**2)**0.5
    
    def __eq__(self, p2: 'Point') -> float:
        return (self.x == p2.x) and (self.y == p2.y)


class AbsSegment(ABC):
    @abstractmethod
    def getLen(self) -> float:
        raise NotImplementedError()


class Segment(AbsSegment):
    def __init__(self, len: float):
        if type(len) not in (int,float):
            raise TypeError('len mus be numeric')
        self._len = len

    def getLen(self) -> float:
        return self._len


class Vector(AbsSegment):
    def __init__(self, p1: Point, p2: Point):
        self.p1, self.p2 = p1, p2

    def getLen(self) -> float:
        return self.p1.getDist(self.p2)

