from abc import ABC, abstractmethod
from typing import Optional
import math
from itertools import product
from shapes.primitives import Point


EPSILON_COS = 1e-7
EPSILON_CIRCLE = 1e-5


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        raise NotImplementedError()

    def __contains__(self, point: Point):
        raise RuntimeError('shape is not localized')


# Напишите на C# или Python библиотеку для поставки внешним клиентам, 
# которая умеет вычислять площадь круга по радиусу и треугольника по трем сторонам. 
# Дополнительно к работоспособности оценим:
# - Юнит-тесты
# - Легкость добавления других фигур
# - Вычисление площади фигуры без знания типа фигуры в compile-time
# - Проверку на то, является ли треугольник прямоугольным

