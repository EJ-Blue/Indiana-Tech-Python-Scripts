class Rectange:
    def __init__ (self, length=0, width=0):
        if width < 0:
            self.width = 0
        else:
            self.width = width
        if length < 0:
            self.length = 0
        else:
            self.length = length 
    def area(self):
        return self.length * self.width    
    def perimeter(self):
        return 2 * (self.length + self.width)
    def perimeter(self):
        return 2 * (self.length + self.width)
    def __str__ (self):
        return f"The length of the rectangle is {self.length} while the width is {self.width}.The area of the rectange is {self.area()}. The perimeter of the rectange is {self.perimeter()}.
        
rec1 = Rectange(10,20)
print(rec1)
print(rec1.length)
print(rec1.width)

rec2 = Rectange(30,40)
print(rec2)
print(rec2.length)
print(rec2.width)

rec3 = Rectange(50,60)
print(rec3)
print(rec3.length)
print(rec3.width)

rec4 = Rectange(70,80)
print(rec4)
print(rec4.length)
print(rec4.width)

rec5 = Rectange(0,90)
print(rec5)
print(rec5.length)
print(rec5.width)