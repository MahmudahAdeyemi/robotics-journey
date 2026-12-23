import sys
sys.path.append("week-01")   

from vector import Vector

robot = Vector(2, 3)
target = Vector(5, 7)
print((target - robot).length())  