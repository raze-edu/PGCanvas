from baseObj import *

class Vertex2D(MathObj):
	__slots__ = 'x', 'y'
	__name__ = 'Vertex2D'
	
	def __init__(self, *args, **kwargs):
		args = [0 if i >= len(args) else args[i] for i in range(len(self.__slots__))]
		super().__init__(*args, **kwargs)
	
	def __repr__(self):
		return f'{self.__name__} < ' + ' | '.join([str(item) for item in self]) + ' >'
	
	def __copy__(self):
		return self.__class__(*[self.__getattribute__(slot) for slot in self.__slots__])
	
	def __eq__(self, other):
		if not isinstance(other, (self.__class__)):
			return False
		for a, b in zip(self, other):
			if a != b:
				return False
		return True
	
	def __iter__(self):
		return [self.__getattribute__(slot) for slot in self.__slots__].__iter__()
	
	def __lt__(self, other):
		assert isinstance(other, (self.__class__)), f'other must be of type VirtualVertex, Vertex or Vector but is {type(other)}'
		return all([a < b for a, b in zip(self, other)])
		
	def __gt__(self, other):
		assert isinstance(other, (self.__class__)), f'other must be of type VirtualVertex, Vertex or Vector but is {type(other)}'
		return all([a > b for a, b in zip(self, other)])
		
	def __tuple__(self):
		return tuple([round(self.__getattribute__(slot)) for slot in self.__slots__])
	
	@classmethod
	def center_off(cls, *verticies):
		return cls.avg_of_objs(*verticies)

	@classmethod
	def create_pivot(cls, vx: Vertex2D, vy: Vertex2D):
		return cls(*[vx.x, vy.y])

	@classmethod
	def from_vector(cls, vector, distance, start=None):
		print((distance / Vertex2D(*vector).hypotenuse))
		if start is None:
		    return cls(*vector) * (distance / Vertex2D(*vector).hypotenuse)
		else:
			return start + cls(*vector) * (distance / Vertex2D(*vector).hypotenuse)
    

	@classmethod
	def random(cls, minmax):
		return cls([rng(*minmax) for item in cls.__slots__])
	
	@property
	def hypotenuse(self):
		return (abs(self.x) ** 2 + abs(self.y) ** 2) ** .5

	@property
	def max_dist(self):
		return max([abs(self.__getattribute__(slot)) for slot in self.__slots__])
	
	def between(self, other, step=.5):
		assert isinstance(other, self.__class__), f'other must be of type Vertex or Vector but is {type(other)}'
		temp = other.relative_to(self) * step
		return self + temp
	
	def rotate(self, degree):
		vect = [self.x, self.y]
		degree = rad(degree)
		vect = (np.array(vect) @ np.array([cos(degree), sin(degree)]), np.array(vect) @ np.array([-sin(degree), cos(degree)]))
		self.x, self.y = vect
		return self
	
	def relative_to(self, other, output=0):
		assert isinstance(other, self.__class__), f'other must be of type VirtualVertex, Vertex or Vector but is {type(other)}'
		if output == 0:
			return self - other
		return self.equalVect(*[val for val in self - other])
	
	def distance(self, other):
		assert isinstance(other, self.__class__), f'other must be of type VirtualVertex, Vertex or Vector but is {type(other)}'
		return sum([axis ** 2 for axis in other - self]) ** .5
	
	def snap(self, other, dist: float = 2.5):
		return self.distance(other) <= dist


if __name__ == '__main__':
    from random import randint as rng
    arr = [Vertex2D(rng(-50,50), rng(-50,50)) for i in range(5)]
    print(arr)
    print(Vertex2D.avg_of_objs(*arr))
    
    print(Vertex2D.center_off(*arr))