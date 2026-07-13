# Copyright 2026 AndycptOrg

import math
import random
import pygame


def turnTrigsToDeg():
    sin = math.sin
    sin1 = math.asin
    cos = math.cos
    cos1 = math.acos
    tan = math.tan
    tan1 = math.atan
    # decorator
    toRadians = lambda func: lambda deg: func(math.radians(deg))
    toDegrees = lambda func: lambda ratio: math.degrees(func(ratio))

    math.sin = toRadians(sin)
    math.cos = toRadians(cos)
    math.tan = toRadians(tan)
    math.asin = toDegrees(sin1)
    math.acos = toDegrees(cos1)


WHITE = (0, 0, 0)
BLACK = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)


class Vector:
    # noinspection PyTypeChecker
    def __init__(self, *values: int | float):
        self._values: tuple = tuple(map(lambda a: float(a), values))
        self._dim: int = len(values)
        self._mag: float = None
        self._unit: Vector = None

    def getValues(self) -> tuple[float]:
        return self._values

    def getDimensions(self) -> int:
        return self._dim

    def getMagnitude(self) -> float:
        if self._mag is not None:
            return self._mag
        self._mag = math.sqrt(sum(value * value for value in self._values))
        return self._mag

    def getUnitVector(self) -> 'Vector':
        if self._unit is not None:
            return self._unit
        mag = self.getMagnitude()
        self._unit = Vector(*(value / mag for value in self._values))
        return self._unit

    def __add__(self, other: 'Vector') -> 'Vector':
        """
        adds two Vectors together
        :param other: other Vector
        :return: one Vector added with another Vector
        """
        if type(other) != Vector:
            raise TypeError(f"Incorrect Type {type(other)}, Vector expected")
        if other.getDimensions() != self._dim:
            raise AssertionError(f"Dimensions of Vectors are unequal")
        return Vector(*map(sum, zip(self._values, other._values)))

    def __sub__(self, other: 'Vector') -> 'Vector':
        return self+(other*-1)

    def __mul__(self, other: int | float) -> 'Vector':
        if type(other) not in (int, float):
            raise AssertionError("\"other\" is not scaler int or float")
        return Vector(*(value * other for value in self._values))

    def __truediv__(self, other):
        if type(other) not in (int, float):
            raise AssertionError("\"other\" is not scaler int or float")
        if not other:
            raise ZeroDivisionError
        return self*1/other

    def __eq__(self, other: 'Vector') -> bool:
        if type(other) != Vector:
            return False
        return other.getValues() == self._values

    def __repr__(self):
        return "("+",".join(map(str,self._values))+")"

    @classmethod
    def dotProduct(cls, V1: 'Vector', V2: 'Vector') -> float:
        """
        returns dot product of two vectors
        :param V1: vector 1
        :param V2: vector 2
        :return: vector 1 dot vector 2
        """
        if Vector != type(V1) or Vector != type(V2):
            raise TypeError(f"Incorrect Types inputted, {type(V1)} {type(V2)} is not Vector Vector")
        assert V1.getDimensions() == V2.getDimensions(), "Dimensions of Vectors are unequal"

        return sum(x*y for x, y in zip(V1.getValues(), V2.getValues()))

    @classmethod
    def crossProduct(cls, V1: 'Vector', V2: 'Vector') -> 'Vector':
        """
        calculates cross product between two vectors
        @param v1: vector1
        @param v2: vector2
        @return: the cross product between v1 and v2
        """
        assert (type(V1) == Vector)
        assert (type(V2) == Vector)
        assert (V1._dim == V2._dim)
        assert (1 <= V1._dim <= 3)
        # base clause
        if V1._dim == 2:
            return V1._values[0] * V2._values[1] - V1._values[1] * V2._values[0]
        # recursive clause
        return Vector(
            *(
                cls.crossProduct(Vector(*(V1._values[x+1:]+V1._values[:x])), Vector(*(V2._values[x+1:]+V2._values[:x])))
                for x in range(V1._dim)
            )
        )

        pass



def vector_tests():
    one_two_three = Vector(1, 2, 3)
    three_four = Vector(3, 4)
    # equality
    assert(one_two_three == Vector(1, 2, 3))
    assert(one_two_three != three_four)
    # int | float constructor equivalency
    assert(one_two_three == Vector(1.0, 2.0, 3.0))
    # getValues
    assert(one_two_three.getValues() == (1.0, 2.0, 3.0))
    assert(three_four.getValues() == (3.0, 4.0))
    # getDimensions
    assert(one_two_three.getDimensions() == 3)
    assert(three_four.getDimensions() == 2)
    # getMagnitude
    assert(Vector(1, 2, 2).getMagnitude() == 3.0)
    assert(three_four.getMagnitude() == 5.0)
    # getUnitVector
    assert(three_four.getUnitVector() == Vector(0.6, 0.8))
    assert(Vector(9, 12, 20).getUnitVector() == Vector(0.36, 0.48, 0.8))
    # __add__
    try:
        one_two_three + three_four
        assert False
    except AssertionError as e:
        assert (str(e) == "Dimensions of Vectors are unequal")
    assert(three_four + Vector(5, 1) == Vector(8, 5))
    assert(one_two_three + Vector(4, 2, 6) == Vector(5, 4, 9))
    # __mul__
    try:
        # noinspection PyTypeChecker
        one_two_three * three_four
        assert False
    except AssertionError as e:
        assert(str(e) == "\"other\" is not scaler int or float")
    assert(one_two_three * 0.5 == Vector(0.5, 1, 1.5))
    assert(three_four * 2.5 == Vector(7.5, 10))
    # __sub__
    try:
        one_two_three - three_four
        assert False
    except AssertionError as e:
        assert(str(e) == "Dimensions of Vectors are unequal")
    assert (three_four - Vector(5, 1) == Vector(-2, 3))
    assert (one_two_three - Vector(4, 2, 6) == Vector(-3, 0, -3))
    # dotProduct
    try:
        Vector.dotProduct(one_two_three, three_four)
        assert False
    except AssertionError as e:
        assert(str(e) == "Dimensions of Vectors are unequal")
    assert(Vector.dotProduct(Vector(3, 5), Vector(5, 4)) == 35.0)
    assert(Vector.dotProduct(one_two_three, Vector(1, 5, 7)) == 32.0)
    # crossProduct
    assert(Vector.crossProduct(Vector(2, 3, 4), Vector(5, 6, 7)) == Vector(-3.0, 6, -3.0))


vector_tests()


class Shape:
    """
    abstract class (aka interface in java) representing all shapes
    """
    def __init__(self, colour: tuple[int, int, int]):
        self._colour = colour

    def getInfo(self) -> tuple:
        """
        returns information of the shape for the pygame.(shape).draw function
        :return: list
        """
        pass

    def changeColour(self, newColour: tuple[int, int, int]) -> None:
        self._colour = newColour

    def collide(self, other: 'Shape') -> bool:
        """
        checks if other shape intersects self
        :param other: the other shape
        :return: if other intersects with self
        """
        pass


class Rectangle(Shape):
    def __init__(self, colour: tuple[int, int, int], topLeftCorner: tuple[int, int], width: int, height: int):
        super(Rectangle, self).__init__(colour)
        self.__topLeft = topLeftCorner
        self.__width = width
        self.__height = height

    def getInfo(self) -> tuple:
        return self._colour, (*self.__topLeft, self.__width, self.__height)

    # noinspection PyPep8Naming
    def collide(self, other: 'Shape') -> bool:

        in_between = (lambda mini, maxi: (lambda value: mini < value < maxi))
        intersected = (lambda x1, x2:
                       (lambda y1, y2:
                        (x1 <= y2) and (y1 <= x2)
                        )
                       )
        if type(other) == Rectangle:
            _, (ox, oy, ow, ol) = other.getInfo()
            (sx, sy), sw, sl = self.__topLeft, self.__width, self.__height

            xAligned = intersected(sx, sx + sw)(ox, ox + ow)
            yAligned = intersected(sy, sy + sl)(oy, oy + ol)
            return xAligned and yAligned
        elif type(other) == Circle:
            _, (ox, oy), oRadius = other.getInfo()
            (sx, sy), sw, sl = self.__topLeft, self.__width, self.__height

            vertical_bound_intersect = in_between(sx, sx + sw)(ox) and in_between(sy - oRadius, sy + sl + oRadius)(oy)
            horizontal_bound_intersect = in_between(sx - oRadius, sx + sw + oRadius)(ox) and in_between(sy, sy + sl)(oy)

            four_corners = (Vector(xVal, yVal) for xVal in (sx, sx + sw) for yVal in (sy, sy + sl))
            circleCenter = Vector(ox, oy)
            four_corners_intersect = any((corner - circleCenter).getMagnitude() <= oRadius for corner in four_corners)

            return vertical_bound_intersect or horizontal_bound_intersect or four_corners_intersect

        return False


class Ellipse(Shape):
    def __init__(self, colour: tuple[int, int, int], topLeftX: int, topLeftY: int, xLen: int, yLen: int):
        super(Ellipse, self).__init__(colour)
        self.__rect = (topLeftX, topLeftY, xLen, yLen)

    def getInfo(self) -> tuple:
        return self._colour, self.__rect


class Circle(Shape):
    def __init__(self, colour: tuple[int, int, int], centerX: int, centerY: int, radius: int):
        super(Circle, self).__init__(colour)
        self.__center = (centerX, centerY)
        self.__radius = radius

    def getInfo(self) -> tuple:
        return self._colour, self.__center, self.__radius

    def collide(self, other: 'Shape') -> bool:
        in_between = (lambda mini, maxi: (lambda value: mini < value < maxi))
        if type(other) == Circle:
            _, ocenter, oradius = other.getInfo()
            ocenter = Vector(ocenter)
            selfcenter = Vector(*self.__center)
            return (ocenter - selfcenter).getMagnitude() <= (self.__radius + oradius)

        elif type(other) == Rectangle:
            (ox, oy), oradius = self.__center, self.__radius
            _, (sx, sy), sw, sl = other.getInfo()

            vertical_bound_intersect = in_between(sx, sx + sw)(ox) and in_between(sy - oradius, sy + sl + oradius)(oy)
            horizontal_bound_intersect = in_between(sx - oradius, sx + sw + oradius)(ox) and in_between(sy, sy + sl)(oy)

            four_corners = (Vector(xVal, yVal) for xVal in (sx, sx + sw) for yVal in (sy, sy + sl))
            circleCenter = Vector(ox, oy)
            four_corners_intersect = any((corner - circleCenter).getMagnitude() <= oradius for corner in four_corners)

            return vertical_bound_intersect or horizontal_bound_intersect or four_corners_intersect


class CircleOutline(Shape):
    def __init__(self, colour: tuple[int, int, int]):
        super(CircleOutline, self).__init__(colour)
        pass


class Line(Shape):
    def __init__(self,
                 colour: tuple[int, int, int],
                 startPos: tuple[int | float, int | float],
                 endPos: tuple[int | float, int | float],
                 width: int = 1):
        super(Line, self).__init__(colour)
        self.__start = startPos
        self.__end = endPos
        self.__width = width

    def getInfo(self) -> tuple:
        return self._colour, self.__start, self.__end, self.__width


class Display:
    def update(self):
        """
        updates display
        :return: None
        """
        pass

    def getDimensions(self) -> tuple[int, int]:
        """
        getter for dimensions of screen
        :return:  dimensions of display
        """
        pass


class Environment:
    def update(self):
        """
        called to update environment to next frame
        :return: None
        """
        pass

    def getEnviromentAsShapes(self, dis: Display) -> list[Shape]:
        """
        converts environment into shapes format
        :return: shapes: list[Shape]
        """
        pass


class GameOfLife(Environment):
    def __init__(self, length: int, height: int, init=0.0):
        self.__x: int = length
        self.__y: int = height
        self.__space = [[init for _ in range(self.__y)] for _ in range(self.__x)]

    def getEnviromentPoint(self, x: int, y: int):
        return self.__space[x][y]

    def setEnviromentPoint(self, x: int, y: int, val):
        """
        set value of point(x,y) to value
        :param x: int
        :param y: int
        :param val: number
        :return: None
        """
        self.__space[x % self.__x][y % self.__y] = val

    def getNeighbors(self, x: int, y: int):
        """
        return set of 8 coordinates that are moore adjacent
        :param x:
        :param y:
        :return:
        """
        return {((x+i) % self.__x, (y+j) % self.__y) for i in range(-1, 2) for j in range(-1, 2)}.difference({(x, y)})

    def print(self):
        print("\n".join([" ".join([str(self.__space[x][y]) for x in range(self.__x)]) for y in range(self.__y)]))

    # noinspection PyPep8Naming
    def update(self):
        tempNew = [[0 for _ in range(self.__y)] for _ in range(self.__x)]
        for i in range(self.__x):
            for j in range(self.__y):
                surroundings = sum([self.getEnviromentPoint(*a) for a in self.getNeighbors(i, j)])
                val = 0
                if self.getEnviromentPoint(i, j) == 1:
                    val = 1 if surroundings in (2, 3) else 0
                else:
                    val = 1 if surroundings == 3 else 0
                tempNew[i][j] = val
        self.__space = tempNew
        return self

    def getEnviroment(self):
        return self.__space.copy()

    # noinspection PyPep8Naming
    def getEnviromentAsShapes(self, dis: Display) -> list[Shape]:
        shapes: list[Shape] = []
        screenX, screenY = dis.getDimensions()
        xIncrement = screenX // self.__x
        yIncrement = screenY // self.__y
        for x, row in [(i*xIncrement, j) for i, j in enumerate(self.__space)]:
            pass
            for y, value in [(k*yIncrement, l) for k, l in enumerate(row)]:
                pass
                shapes.append(Rectangle((int(255*value), int(255*value), int(255*value)), (x, y), xIncrement, yIncrement))
                if value:
                    shapes.append(Ellipse((0, 0, 0), x+1, y+1, xIncrement-2, yIncrement-2))
                # print((x//xIncrement, y//yIncrement, xIncrement, yIncrement))

        return shapes


class BouncingBalls(Environment):
    class Ball:
        def __init__(self, coords: Vector, radius: int, velocity: Vector):
            self.__coords: Vector = coords
            self.__radi = radius
            self.__velocity = velocity

        def updatePos(self) -> None:
            self.__coords += self.__velocity

        def getCoords(self) -> Vector:
            return self.__coords

        def getRadi(self) -> int:
            return self.__radi

        def getVelocity(self) -> Vector:
            return self.__velocity

        def changeVelocity(self, newVel: Vector) -> None:
            self.__velocity = newVel

        def toCircle(self, colour: tuple[int, int, int] = (0, 0, 0)) -> Circle:
            return Circle(colour, *self.__coords.getValues(), self.__radi)

    def __init__(self, numofBalls: int = 10):
        self.__balls: list[BouncingBalls.Ball] = []
        for _ in range(numofBalls):
            self.__balls.append(
                BouncingBalls.Ball(
                    Vector(random.randint(10, 590), random.randint(10, 390)),  # position
                    15,  # radius
                    Vector(random.randint(-20, 20), random.randint(-20, 20))  # velocity
                )
            )
        self.__bounds = (600, 400)

    # noinspection PyPep8Naming
    def update(self):

        # ball collision maths https://ekiefl.github.io/2020/04/24/pooltool-theory/#1-elastic-instantaneous-frictionless
        for ball in self.__balls:
            ball.updatePos()
            newCoords: tuple[float] = ball.getCoords().getValues()
            gravity = Vector(0, 5)
            centre = Vector(*self.__bounds)*0.5
            # gravity
            ball.changeVelocity(ball.getVelocity()+((centre - ball.getCoords())*100*(centre - ball.getCoords()).getMagnitude()**-2))
            # cap velocity from gravity slingshot
            if (ball.getCoords()-centre).getMagnitude() < 1:
                ball.changeVelocity(ball.getVelocity()*0.01)
            ballR: int = ball.getRadi()
            ballVel = list(ball.getVelocity().getValues())
            # if a wall is hit
            if not(ballR <= newCoords[0] <= self.__bounds[0]-ballR):
                ballVel[0] = abs(ballVel[0]) if newCoords[0] < ballR else -abs(ballVel[0])
            if not(ballR <= newCoords[1] <= self.__bounds[1]-ballR):
                ballVel[1] = abs(ballVel[1]) if newCoords[1] < ballR else -abs(ballVel[1])

            ball.changeVelocity(Vector(*ballVel)*0.99)

    def getEnviromentAsShapes(self, dis: Display) -> list[Shape]:
        shapes: list[Shape] = [Circle((10, 10, 10), *ball.getCoords().getValues(), 63) for ball in self.__balls]
        fieldColour = {
            0: (255, 255, 255),
            1: (0, 255, 255),
            2: (255, 0, 255),
            3: (255, 255, 0),
            4: (255, 0, 0),
            5: (0, 255, 0),
            6: (0, 0, 255)
        }
        total_kinetic_energy = 0
        total_gravitational_enegy = 0
        for ball in self.__balls:
            count = 0
            collision = False
            total_kinetic_energy += 0.5 * ball.getVelocity().getMagnitude() ** 2
            total_gravitational_enegy += 0.5 * ball.getCoords().getValues()[1] * Vector(0, 5).getMagnitude()
            for ball1 in self.__balls:
                if ball1 is ball: continue

                distance: float = (ball1.getCoords() - ball.getCoords()).getMagnitude()
                if distance < 73:
                    count += 1
                if distance < 30:
                    collision = True
            shapes.append(
                ball.toCircle(
                    tuple(map(lambda a: 150-a//(count+1), (128, 128, 128))) if not collision else (255, 0, 0)
                )
            )
            shapes.append(
                Line(
                    (255, 0, 0),
                    ball.getCoords().getValues(),
                    (ball.getCoords()+ball.getVelocity().getUnitVector()*ball.getRadi()).getValues()
                )
            )
        print(total_kinetic_energy, total_gravitational_enegy, total_gravitational_enegy+total_kinetic_energy, sep="\n")
        print()
        # extra mouse functionality testing
        mouseCurrent = Rectangle((0, 255, 0), tuple(x-5 for x in pygame.mouse.get_pos()), 10, 40)
        centerCircle = Circle((0, 255, 0), *((Vector(*self.__bounds)*0.5).getValues()), 5)
        """
        center = Rectangle((0, 255, 0), (585, 390), 30, 25)
        if center.collide(mouseCurrent):
            center.changeColour((255, 0, 0))
        """

        if mouseCurrent.collide(centerCircle):
            mouseCurrent.changeColour((0, 0, 255))
        shapes.append(centerCircle)
        # shapes.append(center)
        shapes.append(mouseCurrent)

        return shapes


class EquationBased(Environment):
    class Entity:
        """
        circle wrapper
        """
        def __init__(self, position: list[float], alpha: int = 180, beta: float = 2.0):
            self.__colour = (0, 255, 0)
            self.__pos = Vector(*position)
            self.__direction = Vector(random.randint(-10, 10), random.randint(-10, 9)+0.5).getUnitVector()
            self.__a = alpha  # default rotation
            self.__b = beta  # multiplication factor

        def getPos(self) -> Vector:
            return self.__pos

        def getDirection(self) -> Vector:
            return self.__direction

        def getColour(self) -> tuple[int, int, int]:
            return self.__colour

        def setColour(self, newColour: tuple[int, int, int]):
            isValidColour = all(map(lambda val: 0 <= val <= 255, newColour))
            if not isValidColour:
                raise ValueError("newColour has values exceeding 255 or below 0")
            self.__colour = newColour

        def update(self) -> 'EquationBased.Entity':
            return self.getNewState()


        def getNewState(self, newDirection: Vector, newPos: Vector) -> 'EquationBased.Entity':
            raise NotImplementedError
            self.__direction = newDirection
            self.__pos = newPos
            pass

        def toCircle(self) -> Circle:
            return Circle(self.__colour, *map(int, self.__pos.getValues()), 10)

    def __init__(self, numEntities, globalAlpha: int = 20, globalBeta: float = 2.0):
        # TODO: implement
        self.__things = [EquationBased.Entity([random.randint(0, 800) for _ in range(2)], globalAlpha, globalBeta) for _ in range(numEntities)]
        pass

    def update(self):
        newEnt = []
        for thing in self.__things:
            lCount = 0
            rCount = 0
            for thing1 in self.__things:
                if thing1==thing:
                    continue
                # if in detection radius
                differenceVector = thing1.getPos()-thing.getPos()
                if differenceVector.getMagnitude() < 10:
                    math.acos(Vector.dotProduct(differenceVector, thing.getDirection())/differenceVector.getMagnitude())

        pass

    def getEnviromentAsShapes(self, dis: Display) -> list[Shape]:
        shapes = []
        for thing in self.__things:
            shapes.append(thing.toCircle())
            shapes.append(Line(RED, thing.getPos().getValues(), (thing.getPos()+thing.getDirection()).getValues()))

        pass
        return shapes


class PyDisplay(Display):
    def __init__(self, width, height):
        super(PyDisplay, self).__init__()
        pygame.init()
        self.__SCREEN_WIDTH = width
        self.__SCREEN_HEIGHT = height
        self.__screen = pygame.display.set_mode((self.__SCREEN_WIDTH, self.__SCREEN_HEIGHT))
        self.__clock = pygame.time.Clock()

    def run(self, env: Environment, onPress: bool = False):
        done = False
        self.draw(env)
        while not done:
            events = pygame.event.get()
            # if the red X is pressed on the window bar thingy
            if any(event.type == pygame.QUIT for event in events):
                done = True

            keyIsPressed = any(event.type == pygame.KEYDOWN for event in events)
            if not onPress or (onPress and keyIsPressed):
                # print(pygame.mouse.get_pos())
                env.update()
                self.draw(env)
                pygame.display.flip()  # update screen
            self.__clock.tick(20)  # TODO: update to need
        pygame.quit()

    def draw(self, env: Environment):
        """
        draws environment
        :param env: environment to be drawn
        :return: None
        """
        pygame.draw.rect(self.__screen, (0, 0, 0), (0, 0, self.__SCREEN_WIDTH, self.__SCREEN_HEIGHT))
        lookup = {
            Rectangle: pygame.draw.rect,
            Ellipse: pygame.draw.ellipse,
            Circle: pygame.draw.circle,
            Line: pygame.draw.line
        }
        # print(len(env.getEnviromentAsShapes(self)))
        for shapes in env.getEnviromentAsShapes(self):
            """
            if type(shapes) == Rectangle:
                pygame.draw.rect(self.__screen, *shapes.getInfo())
            elif type(shapes) == Ellipse:
                pygame.draw.ellipse(self.__screen, *shapes.getInfo())
            elif type(shapes) == Circle:
                pygame.draw.circle(*shapes.getInfo())
            else:
                pass
            """
            lookup.get(type(shapes))(self.__screen, *shapes.getInfo())

    def getDimensions(self):
        return self.__SCREEN_WIDTH, self.__SCREEN_HEIGHT








def GOLInit():
    env = GameOfLife(60, 40, 0)
    env.print()
    for _ in range(200):
        env.setEnviromentPoint(random.randint(0, 100), random.randint(0, 100), 1)
    inp = "exit"#input()
    while inp != "exit":
        env.update()
        # env.print()
        inp = input()
    return env

def BBInit():
    env = BouncingBalls(5)
    return env


if __name__ == "__main__":

    env = BBInit()
    DISPLAY = True
    if not DISPLAY: quit()

    screen = PyDisplay(600, 400)
    screen.run(env)

