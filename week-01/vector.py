import math
class Vector():
    def __init__(self,x,y):
        self.x = x
        self.y = y 
    def __str__(self):
        return f"Vector({self.x},{self.y})"
    def add(self,other):
        if not isinstance(other,Vector):
            raise TypeError("Can only add a Vector to a Vector")
        v1 =Vector(self.x + other.x, self.y + other.y)
        return v1
    def scale(self,k):
        v1 = Vector(self.x * k, self.y * k)
        return v1
    def length(self):
        return(math.sqrt(self.x**2 + self.y**2))
    def __add__(a,b):
        if not isinstance(a,Vector) or not isinstance(b,Vector):
            raise TypeError("Can only add a Vector to a Vector")
        return Vector(a.x + b.x, a.y + b.y)
    def __mul__(a,k):
        if not isinstance(a,Vector):
            raise TypeError("A must be a vector")
        return Vector(a.x * k, a.y * k)
    def __rmul__(self, k):
        return self.scale(k)
    def __eq__(a,b):
        if not isinstance(other, Vector):
            return False
        return a.x == b.x and a.y == b.y
    
if __name__ == "__main__":
    # a = Vector(2, 3)
    # b = Vector(4, -1)
    # print(a.add(b))           
    # print(Vector(3, 1).scale(-2))
    # print(Vector(3, 4).length())
    # print(a)
    # print(a + b) 
    # print(a * 2)  
    # print(2 * a)   
    i = Vector(1, 0)
    j = Vector(0, 1)
    v = 3 * i + (-2) * j
    print(v)                     # Vector(3, -2)
    print(v == Vector(3, -2))    # True