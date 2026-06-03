from baseObj import *

class Vector2D(MathObj):
    __slots__ = 'x', 'y'
    __name__ = 'Vector2D'

    def __init__(self, *args, **kwargs):
        args = [0 if i >= len(args) else args[i] for i in range(len(self.__slots__))]
        super().__init__(*args, **kwargs)
        self.normalize()

    @classmethod
    def from_points(cls, _from, _to):
        return cls(*_to - _from)

    def __repr__(self):
        return f'{self.__name__} < ' + ' | '.join([str(item) for item in self]) + ' >'

    def __copy__(self):
        return self.__class__(*[self.__getattribute__(slot) for slot in self.__slots__])

    def __iter__(self):
        return [self.__getattribute__(slot) for slot in self.__slots__].__iter__()

    def __eq__(self, other):
        if not isinstance(other, (self.__class__)):
            return False
        for a, b in zip(self, other):
            if a != b:
                return False
        return True

    def normalize(self):
        total = sum([abs(val) for val in self])
        [self.__setattr__(slot, v) for slot, v in zip(self.__slots__, [val / total for val in self])]

    def rotate(self, degree, new=False):
        vect = [self.x, self.y]
        degree = rad(degree)
        vect = (np.array(vect) @ np.array([cos(degree), sin(degree)]), np.array(vect) @ np.array([-sin(degree), cos(degree)]))
        if new:
            return self.__class__(*vect)
        else:
            self.x, self.y = vect
            return self
    
    @property
    def qrot(self):
        return (self, ) + tuple(self.rotate(i * 90, new=True) for i in range(1, 4))

