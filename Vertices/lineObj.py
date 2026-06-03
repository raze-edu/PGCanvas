from pointObj import *
from vectorObj import *

class Line:
    def __init__(self, a:Vertex2D, b:Vertex2D):
        self.a, self.b = a, b

    def __repr__(self):
        return f'{self.a} => {self.b}'

    @property
    def a2b(self):
        '''
        return Vector2D pointing from a to b
        '''
        return Vector2D.from_points(self.a, self.b)

    @property
    def b2a(self):
        '''
        return Vector2D pointing from a to b
        '''
        return Vector2D.from_points(self.b, self.a)

    def __len__(self):
        return (self.a - self.b).hypotenuse

    def rotate_a(self, degree):
        self.a = self.b - (self.b - self.a).rotate(degree)

    def rotate_b(self, degree):
        self.b = self.a - (self.a - self.b).rotate(degree)

    def expand(self, size, style=None):
        a = [Vertex2D.from_vector(self.a2b.qrot[-1], size, start=self.a),
            Vertex2D.from_vector(self.a2b.qrot[1], size, start=self.a)]
        b = [Vertex2D.from_vector(self.b2a.qrot[-1], size, start=self.b),
            Vertex2D.from_vector(self.b2a.qrot[1], size, start=self.b)]
        return a, b
        
if __name__ == '__main__':
    test = Line(Vertex2D(0, 0), Vertex2D(5, 5))
    print(test)
    for i in range(8):
        test.rotate_b(45)
        print(test, test.__len__())

    print(test.a2b, Vertex2D.from_vector(test.a2b, test.__len__()))
    print(test.expand(1))