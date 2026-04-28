'''Define a base class Shape with a method area(). 
Then, create two subclasses Rectangle and Circle that inherit from Shape and implement their own area() methods. 
Finally, create instances of both subclasses and print their areas'''

class Shape:
    def __init__(self):
        #self.area = area
        pass
    def __str__(self):
        return f"Thanks for printing this function in Shape-Class.This is from the Super Class Shape."
class Rectangle(Shape):
    def __init__(self,length,width):
        #Shape.__init__(area)
        self.length = length
        self.width = width
    def RA(self):
        return self.length * self.width
class Circle(Shape):
    def __init__(self,radius):
        #Shape.__init__(area)
        self.radius = radius
    def CA(self):
        return 3.14 * (self.radius ** 2)
r1 = Rectangle(12,13)    
#print(r1.RA())
print(f"area of rectange = {r1.RA()}.")

c1 = Circle(15)
print(f"area of circle = {c1.CA()}")

#Inheritance version
print(r1)
print(c1)


