import math


class Point:
    def __init__(self, x=0.0, y=0.0):
        self.__x = float(x)
        self.__y = float(y)

    def getx(self):
        return self.__x

    def gety(self):
        return self.__y

    def distance_from_xy(self, x, y):
        return distance(self.__x, self.__y, x, y)

    def distance_from_point(self, point):
        return distance(self.__x, self.__y, point.getx(), point.gety())


class Triangle:
    def __init__(self, vertice1, vertice2, vertice3):
        self.__x1, self.__y1 = vertice1.getx(), vertice1.gety()
        self.__x2, self.__y2 = vertice2.getx(), vertice2.gety()
        self.__x3, self.__y3 = vertice3.getx(), vertice3.gety()

    def perimeter(self):
        self.__l1 = distance(self.__x1, self.__y1, self.__x2, self.__y2)
        self.__l2 = distance(self.__x2, self.__y2, self.__x3, self.__y3)
        self.__l3 = distance(self.__x3, self.__y3, self.__x1, self.__y1)
        p = self.__l1 + self.__l2 + self.__l3
        return p


def distance(x1, y1, x2, y2):
    x = x2 - x1
    y = y2 - y1
    dist = math.hypot(x, y)
    return dist


triangle1 = Triangle(Point(0, 0), Point(1, 0), Point(0, 1))
triangle2 = Triangle(Point(0, 0), Point(5, 0), Point(0, 2))
triangle3 = Triangle(Point(0, 0), Point(5, 0), Point(0, -2))
print(triangle1.perimeter())
print(triangle2.perimeter())
print(triangle3.perimeter())
