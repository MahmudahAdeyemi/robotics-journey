import math
class Vector:
    def __init__(self,x,y):
        self.x = x
        self.y = y 

    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def add(self,other):
        if not isinstance(other,Vector):
            raise TypeError("Can only add a Vector to a Vector")
        v1 =Vector(self.x + other.x, self.y + other.y)
        return v1
    
    def scale(self,k):
        return Vector(self.x * k, self.y * k)
    
    def length(self):
        return math.sqrt(self.x**2 + self.y**2)
    
    def __add__(self,other):
        return self.add(other)
    
    def __mul__(self,k):
        return self.scale(k)
    
    def __rmul__(self, k):
        return self.scale(k)
    
    def __eq__(self,other):
        if not isinstance(other, Vector):
            return False
        return self.x == other.x and self.y == other.y
    
    def __sub__(self,other):
        if not isinstance(other,Vector):
            raise TypeError("Can only subtract a Vector from a Vector")
        return Vector(self.x-other.x,self.y-other.y)
    
    def normalize(self):
        length = self.length()
        if length == 0:
            raise ValueError("Cannot normalize a zero vector")
        return Vector(self.x / length, self.y / length)
    

if __name__ == "__main__":
    a = Vector(2, 3)
    b = Vector(4, -1)
    print(a.add(b))           
    print(Vector(3, 1).scale(-2))
    print(Vector(3, 4).length())
    print(a)
    print(a + b) 
    print(a * 2)  
    print(2 * a)   
    i = Vector(1, 0)
    j = Vector(0, 1)
    v = 3 * i + (-2) * j
    print(v)                
    print(v == Vector(3, -2))    
    robot = Vector(2, 3)
    target = Vector(5, 7)
    print(target - robot)      
    print((target - robot).length())   
    print(Vector(3, 4).normalize())