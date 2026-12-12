class Robot:
    def __init__(self,name):
        self.name = name
        self.x = 0
        self.y = 0
    def move(self,dx,dy):
        self.x += dx
        self.y +=dy
    def __str__(self):
        return f"{self.name} at ({self.x}, {self.y})"

if __name__ == "__main__":
    r = Robot("R1")
    r.move(3, 4)
    print(r)
    
